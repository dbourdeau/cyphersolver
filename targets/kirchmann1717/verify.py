"""Replay for targets/kirchmann1717 (filed as flemming1716/kirchmann-1716-17 in PR #1618) (standard library only).

Without a key file:   python3 verify.py
  - rebuilds every *_settled.tsv of the 0050R-0080R pages from its two readings by the merge rule (merge());
  - prints group counts and agreement per page.
With the key table:   python3 verify.py --key R5075.tsv [--lexicon fr_words.json]
  - decodes every settled page with the cancel rule and compares with decode/<page>.txt;
  - reruns the ground-truth tests against the period clears (1,000 shuffled keys, seed 1717);
  - with a lexicon (JSON list of French words), reruns the language tests too.
The key table is keys/R5075_key.tsv (our transcription of DECODE record R5075, HStA Dresden 10026 Loc. 03233/02 ca.
f. 135; included 11 Dec 2026). Its format:
tab-separated `number<TAB>form<TAB>value`, form = plain or struck, value = a letter (a, b, ... ch, st) or a name in
square brackets; lines starting with '#' or 'number' are skipped.
"""
import csv, difflib, json, random, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
T = HERE / 'transcriptions'
MERGED = ['0050R', '0051L', '0051R', '0060L', '0060R', '0061L', '0061R', '0062L', '0062R', '0063R', '0064L', '0080R']
PAGES = ['0046R', '0047L', '0052R', '0059R'] + MERGED
CATCHWORDS = {'0060L': {'25'}, '0061L': {'24'}}   # catchword runs dropped from the settled files
GT = [  # (name, clear file, [(page, excluded runs)])
    ('G1 Kirchmann 26 Dec 1716', 'C0048R_0049L.txt', [('0046R', {'1', '2'}), ('0047L', set())]),
    ('G2 Manteuffel to Kirchmann 5 Jan 1717', 'C0054R.txt', [('0052R', {'1'})]),
    ('G3 26 Dec 1716 continued', 'C0049_items3-PS.txt', [('0050R', set()), ('0051L', set()), ('0051R', set())]),
    ('G4 Manteuffel to Kirchmann, mid-Jan 1717', 'C0065_0067.txt', [('0063R', set()), ('0064L', set())]),
    ('G5 Pro memoria pour Loss', 'C0080L_col.txt', [('0080R', {'1', '2'})]),
]
LANG = [('N1 Kirchmann, The Hague, 3 Jan 1717, p. 42', [('0059R', set())]),
        ('N1 continued, pp. 42v-45', [(p, set()) for p in ['0060L', '0060R', '0061L', '0061R', '0062L', '0062R']])]

def rows(p):
    return list(csv.DictReader((l for l in open(p, encoding='utf-8') if not l.startswith('#')), delimiter='\t'))

def opts(t):
    if t.startswith('x{'): return {'x' + o for o in t[2:-1].split('|')}
    if t.startswith('{'): return set(t[1:-1].split('|'))
    return {t}

def doubtful(t): return t.startswith('{') or t.startswith('x{')

def merge(a_rows, b_rows):
    """agree -> value; one reader {a|b} and the other's value among them -> that value; else {both} hole; unmatched -> {?}"""
    B = [t for r in b_rows for t in r['numbers'].split()]
    flat = [(i, t) for i, r in enumerate(a_rows) for t in r['numbers'].split()]
    a = [t for _, t in flat]; out = list(a)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=B, autojunk=False).get_opcodes():
        if op == 'equal': continue
        for k in range(i1, i2):
            m = j1 + (k - i1); b = B[m] if (op == 'replace' and m < j2) else None
            x = a[k]
            if b is None: out[k] = '{?}'; continue
            if doubtful(x) and not doubtful(b) and b in opts(x): out[k] = b; continue
            if doubtful(b) and not doubtful(x) and x in opts(b): out[k] = x; continue
            u = opts(x) | opts(b); out[k] = '{' + '|'.join(sorted(u)) + '}' if len(u) > 1 else x
    toks = {}
    for (i, _), v in zip(flat, out): toks.setdefault(i, []).append(v)
    return [(r['run_no'], ' '.join(toks.get(i, []))) for i, r in enumerate(a_rows)]

def load_key(p):
    plain, struck = {}, {}
    for line in open(p, encoding='utf-8'):
        if line.startswith('#') or line.startswith('number'): continue
        n, form, val = line.rstrip('\n').split('\t')[:3]
        (struck if form == 'struck' else plain)[int(n)] = val
    return plain, struck

def decode_tokens(toks, plain, struck):
    """The key's rule: a number struck through with one line is significant and cancels the number before it."""
    out = []
    for t in toks:
        if t.startswith('{'): out.append('?'); continue
        s = t.startswith('x'); n = int(t[1:] if s else t)
        if s:
            if out: out.pop()
            out.append(struck.get(n, '?'))
        else:
            out.append(plain.get(n, '?'))
    return out

def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
    return ''.join(c for c in s if c.isalpha()).replace('j', 'i').replace('v', 'u')

def segments(items):
    segs, cur = [], ''
    for v in items:
        if v.startswith('[') or v == '?':
            if cur: segs.append(cur); cur = ''
        else: cur += v
    if cur: segs.append(cur)
    return [norm(s) for s in segs]

def settled_runs(page, excl):
    return [r['numbers'].split() for r in rows(T / f'{page}_settled.tsv') if r['run_no'] not in excl]

def shuffled(plain, struck, rng):
    pl = [n for n, v in plain.items() if not v.startswith('[')]; st = [n for n, v in struck.items() if not v.startswith('[')]
    p2, s2 = dict(plain), dict(struck)
    v = [plain[n] for n in pl]; rng.shuffle(v); p2.update(zip(pl, v))
    v = [struck[n] for n in st]; rng.shuffle(v); s2.update(zip(st, v))
    return p2, s2

def gt_score(runs, plain, struck, clear):
    segs = [s for t in runs for s in segments(decode_tokens(t, plain, struck))]
    dec = '|'.join(segs); tot = sum(map(len, segs))
    sm = difflib.SequenceMatcher(a=dec, b=clear, autojunk=False)
    m = sum(b.size for b in sm.get_matching_blocks() if b.size >= 3)
    return m / tot if tot else 0.0, m, tot

SHORT = {'a','y','le','la','de','du','en','un','il','et','ne','je','me','ce','se','sa','si','on','ou','au','qu','lu','eu','nu','ni','ma','mo','ta','te','tu','vu','su','pu','l','d','s','n','j','c','m','t'}
ARCH = ['avoit','avoient','etoit','etoient','seroit','seroient','auroit','auroient','pourroit','feroit','devoit','vouloit','faisoit','tems','scavoir','seur','connoitre','paroit','paroitre','foiblesse','foible','czar','dannemarc','pologne','prusse','suede','saxe','moscovites','moscovie']

def strip(w):
    # as the frozen scorer: accents removed, letters only, but no j->i or v->u (so lexicon words with v or j cannot
    # match the decode, which has u and i; this lowers the score and is kept to reproduce the frozen figures)
    return ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn' and c.isalpha())

def cover_fn(lexicon):
    W = {strip(w) for w in json.load(open(lexicon, encoding='utf-8')) if len(strip(w)) >= 3} | set(ARCH)
    L = max(map(len, W))
    def cover(s):
        best = [0] * (len(s) + 1)
        for i in range(1, len(s) + 1):
            best[i] = best[i - 1]
            for k in range(1, min(L, i) + 1):
                w = s[i - k:i]
                if ((k >= 3 and w in W) or (k <= 2 and w in SHORT)) and best[i - k] + k > best[i]: best[i] = best[i - k] + k
        return best[-1]
    return cover

def lang_score(runs, plain, struck, cover):
    segs = [s for t in runs for s in segments(decode_tokens(t, plain, struck))]
    tot = sum(map(len, segs)); return (sum(map(cover, segs)) / tot if tot else 0.0), tot

def main():
    args = sys.argv[1:]
    print('Merge rule replay (two readings -> settled):')
    for p in MERGED:
        a, b = rows(T / f'{p}_A.tsv'), rows(T / f'{p}_B.tsv')
        got = [(rn, nums) for rn, nums in merge(a, b) if rn not in CATCHWORDS.get(p, set())]
        want = [(r['run_no'], r['numbers']) for r in rows(T / f'{p}_settled.tsv')]
        na = sum(len(r['numbers'].split()) for r in a)
        print(f'  {p}: {na} groups, settled file {"reproduced" if got == want else "DIFFERS"}')
    if '--key' not in args:
        print('No --key given: decodes and scores need the R5075 table: python3 verify.py --key keys/R5075_key.tsv'); return
    plain, struck = load_key(args[args.index('--key') + 1])
    for p in PAGES:
        lines = []
        for r in rows(T / f'{p}_settled.tsv'):
            items = decode_tokens(r['numbers'].split(), plain, struck)
            lines.append(f"{r['run_no']}\t{r['anchor_words']}\t" + ''.join(v if not v.startswith('[') else ' ' + v + ' ' for v in items))
        new = '\n'.join(lines) + '\n'; old = (HERE / 'decode' / f'{p}.txt').read_text(encoding='utf-8')
        print(f'  decode {p}: {"identical" if new == old else "DIFFERS"}')
    for name, cf, parts in GT:
        runs = [t for p, ex in parts for t in settled_runs(p, ex)]
        clear = norm(' '.join(l for l in open(HERE / 'clear' / cf, encoding='utf-8') if not l.startswith('#')))
        real = gt_score(runs, plain, struck, clear); rng = random.Random(1717)
        nulls = [gt_score(runs, *shuffled(plain, struck, rng), clear)[0] for _ in range(1000)]
        print(f'{name}: {real[0]:.4f} ({real[1]}/{real[2]}), null max {max(nulls):.4f}; pass mark 0.80')
    if '--lexicon' in args:
        cover = cover_fn(args[args.index('--lexicon') + 1])
        for name, parts in LANG:
            runs = [t for p, ex in parts for t in settled_runs(p, ex)]
            real = lang_score(runs, plain, struck, cover); rng = random.Random(1717)
            n1 = max(lang_score(runs, *shuffled(plain, struck, rng), cover)[0] for _ in range(1000))
            n2 = []
            for _ in range(1000):
                t2 = []
                for t in runs: t = t[:]; rng.shuffle(t); t2.append(t)
                n2.append(lang_score(t2, plain, struck, cover)[0])
            print(f'{name}: language {real[0]:.4f} over {real[1]} letters; null max {n1:.4f} (shuffled key), {max(n2):.4f} (shuffled order)')

if __name__ == '__main__':
    main()
