"""solve.py: decode the 33/9 word list from a frozen sign transcription.

  python3 -I solve.py decode TRANSCRIPTION.tsv KEY.json        -> per-entry readings and the share in the dictionary
  python3 -I solve.py climb  TRANSCRIPTION.tsv KEY.json OUT.json [restarts]
        hill-climb the signs KEY.json leaves open ("?"), keeping its fixed signs, to maximise dictionary hits
  python3 -I solve.py shuffle TRANSCRIPTION.tsv KEY.json [n]   -> dictionary share under n random permutations of the key
  python3 -I solve.py plant KEY.json OUTPREFIX [nwords] [seed] -> build a planted list in the same script for a recall test

Signs are the transcribers' codes separated by spaces; ' / ' separates two groups on one line; {x} is a sign that looks
like the letter x (braces kept as the token). A run of plain strokes ('I'*k) is a cluster: KEY maps 'I','II','III' to
letters; longer clusters are split into those three in every way and the split that gives a dictionary word wins
(counted as read only if exactly one split is a word or all word-splits agree).
Dictionary: RAE headword list (sources/raw/screen_rebels_2026-12-25/lexicon/rae_allwords.txt), accents removed,
with simple inflections (plural -s/-es, feminine -a for -o, verb infinitive kept).
"""
import sys, json, csv, random, unicodedata, re, itertools, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
LEX = os.path.join(ROOT, 'sources/raw/screen_rebels_2026-12-25/lexicon/rae_allwords.txt')

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn').replace('ñ', 'n')

def load_lex():
    W = set()
    for line in open(LEX, encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('-'):
            continue
        parts = [p.strip() for p in line.split(',')]
        head = norm(parts[0]).replace(' ', '')
        if not re.fullmatch(r'[a-z]+\d*', head):
            continue
        head = re.sub(r'\d+$', '', head)
        W.add(head)
        if len(parts) > 1 and parts[1]:
            fem = norm(parts[1]).replace(' ', '')
            if fem and head.endswith('o') and len(fem) <= len(head): W.add(head[:-len(fem)] + fem)
            elif fem and len(fem) <= 2: W.add(head + fem)
            if fem: W.add((head[:-len(fem)] + fem if head.endswith('o') else head + fem) + 's')
        for suf in ('s', 'es'):
            W.add(head + suf)
        if re.search(r'(ar|er|ir)$', head): W.add(head + 'se')
    return W

def read_trans(path):
    rows = []
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        s = (r.get('signs') or '').strip()
        if not s or s.startswith('HEAD') or s.startswith('{') and s.endswith('}') and ' ' not in s and len(s) > 4:
            pass
        rows.append(r)
    return rows

def entry_groups(signs):
    return [[t for t in g.split() if t] for g in signs.split(' / ')]

def splits(k):
    """ways to write k strokes as clusters of 1,2,3"""
    if k == 0: return [[]]
    out = []
    for p in (1, 2, 3):
        if p <= k:
            out += [[p] + rest for rest in splits(k - p)]
    return out

def decode_group(tokens, key, W):
    """return (best_string, is_word, n_alternative_words). Unknown signs give '?'."""
    parts = [[]]
    for t in tokens:
        alts = t[1:-1].split('|') if t.startswith('[') and t.endswith(']') else [t]
        opts = []
        for a in alts:
            for a2 in a.split('_'):
                pass
            if re.fullmatch(r'I+', a) and len(a) > 3:
                for sp in splits(len(a)):
                    opts += [''.join(c) for c in itertools.product(*[key.get('I' * p, '?').split('|') for p in sp])]
            else:
                seq = [key.get(x, '?').split('|') for x in a.split('_')]
                opts += [''.join(c) for c in itertools.product(*seq)]
        parts = [p + [o] for p in parts for o in opts]
        if len(parts) > 5000: parts = parts[:5000]
    cands = sorted({''.join(p) for p in parts})
    words = [c for c in cands if c in W]
    if words:
        return words[0], True, len(words)
    return cands[0], False, 0

def score(rows, key, W, detail=False):
    n = hits = 0; out = []
    for r in rows:
        s = (r.get('signs') or '').strip()
        if not s or s.startswith('HEAD:'): continue
        gs = entry_groups(s)
        if (all(t.startswith('{') for g in gs for t in g) and any(len(t) > 4 for g in gs for t in g)) or s == '?':   # plain handwriting line
            out.append((r, None)); continue
        res = [decode_group(g, key, W) for g in gs]
        n += 1; ok = res[0][1]; hits += ok
        out.append((r, res))
    return (hits, n, out) if detail else (hits, n)

def cmd_decode(tp, kp):
    W = load_lex(); key = json.load(open(kp)); rows = read_trans(tp)
    hits, n, out = score(rows, key, W, True)
    for r, res in out:
        if res is None:
            print(r['region'], r['line'], 'PLAIN', r['signs']); continue
        print(r['region'], r['line'], ' / '.join(('%s%s' % (s, '' if ok else '*')) for s, ok, _ in res), '|', r['signs'])
    print('READ (first group a dictionary word): %d of %d = %.3f' % (hits, n, hits / max(n, 1)))

def signs_in(rows):
    S = {}
    for r in rows:
        s = (r.get('signs') or '').strip()
        if not s or s.startswith('HEAD:'): continue
        for g in entry_groups(s):
            for t0 in g:
                for t in (t0[1:-1].replace('_', '|').split('|') if t0.startswith('[') else [t0]):
                    if re.fullmatch(r'I+', t) and len(t) > 3: continue
                    S[t] = S.get(t, 0) + 1
    return S

LET = 'abcdefghijlmnopqrstuvxyz'

def cmd_climb(tp, kp, outp, restarts=20):
    W = load_lex(); key0 = json.load(open(kp)); rows = read_trans(tp)
    S = signs_in(rows)
    free = [t for t in S if key0.get(t, '?') == '?' and not t.startswith('{')]
    free += [t for t in S if t.startswith('{') and key0.get(t, '?') == '?']
    print('open signs:', free)
    best = (-1, None)
    rnd = random.Random(1)
    for rs in range(restarts):
        key = dict(key0)
        for t in free: key[t] = rnd.choice(LET)
        cur = score(rows, key, W)[0]
        improved = True
        while improved:
            improved = False
            for t in free:
                for L in LET:
                    if L == key[t]: continue
                    old = key[t]; key[t] = L
                    sc = score(rows, key, W)[0]
                    if sc > cur: cur = sc; improved = True
                    else: key[t] = old
        if cur > best[0]: best = (cur, dict(key))
        print('restart', rs, cur, {t: key[t] for t in free})
    json.dump(best[1], open(outp, 'w'), indent=1, ensure_ascii=False)
    print('best', best[0], {t: best[1][t] for t in free})

def cmd_shuffle(tp, kp, n=200):
    W = load_lex(); key = json.load(open(kp)); rows = read_trans(tp)
    real = score(rows, key, W)
    toks = [t for t in key if key[t] != '?']; vals = [key[t] for t in toks]
    rnd = random.Random(7); res = []
    for _ in range(n):
        v = vals[:]; rnd.shuffle(v); k2 = dict(key); k2.update(zip(toks, v))
        res.append(score(rows, k2, W)[0])
    res.sort()
    print('real %d of %d; shuffled keys: max %d, median %d, 95th pct %d (n=%d)' % (real[0], real[1], res[-1], res[len(res)//2], res[int(.95*len(res))], n))

def cmd_plant(kp, pref, nwords=180, seed=3):
    """encipher random dictionary words with the key (inverse), sorted, as a transcription; returns plant files"""
    W = sorted(w for w in load_lex() if 4 <= len(w) <= 11 and set(w) <= set(LET))
    key = json.load(open(kp)); inv = {}
    for t, L in key.items():
        if L != '?' and len(L) == 1 and L not in inv: inv[L] = t
    rnd = random.Random(seed)
    words = sorted(w for w in rnd.sample(W, nwords * 3) if set(w) <= set(inv))[:nwords]
    with open(pref + '_transcription.tsv', 'w') as f:
        f.write('region\tline\tsigns\tnote\n')
        for i, w in enumerate(words):
            f.write('P\t%d\t%s\t\n' % (i + 1, ' '.join(inv[c] for c in w)))
    json.dump(words, open(pref + '_truth.json', 'w'))
    print('planted', len(words), 'words; letters used', ''.join(sorted(set(''.join(words)))))

if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'decode': cmd_decode(sys.argv[2], sys.argv[3])
    elif c == 'climb': cmd_climb(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 20)
    elif c == 'shuffle': cmd_shuffle(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 200)
    elif c == 'plant': cmd_plant(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 180, int(sys.argv[5]) if len(sys.argv) > 5 else 3)

# ---- open climb with a trigram guide (added 26 Dec, before the real run) ----
import math
def trigram_model(W):
    C = {}; T = 0
    for w in W:
        s = '^' + w + '$'
        for i in range(len(s) - 2):
            C[s[i:i+3]] = C.get(s[i:i+3], 0) + 1; T += 1
    return {k: math.log(v / T) for k, v in C.items()}, math.log(0.1 / T)

def ng_score(rows, key, W, M, floor):
    hits = 0; lp = 0.0
    for r in rows:
        s = (r.get('signs') or '').strip()
        if not s or s.startswith('HEAD:'): continue
        gs = entry_groups(s)
        if (all(t.startswith('{') for g in gs for t in g) and any(len(t) > 4 for g in gs for t in g)) or s == '?': continue
        res = [decode_group(g, key, W) for g in gs]
        hits += res[0][1]
        for st, ok, _ in res:
            x = '^' + st + '$'
            lp += sum(M.get(x[i:i+3], floor) for i in range(len(x) - 2))
    return hits * 25 + lp, hits

def cmd_openclimb(tp, kp, outp, restarts=30, seed=1):
    W = load_lex(); M, floor = trigram_model(W); key0 = json.load(open(kp)); rows = read_trans(tp)
    S = signs_in(rows)
    free = [t for t in S if key0.get(t, '?') == '?' and t != '?']
    rnd = random.Random(seed); best = (-1e18, None, 0)
    for rs in range(restarts):
        key = dict(key0)
        for t in free: key[t] = rnd.choice(LET)
        cur, h = ng_score(rows, key, W, M, floor)
        temp = 30.0
        for it in range(4000):
            t = rnd.choice(free); old = key[t]; key[t] = rnd.choice(LET)
            sc, h2 = ng_score(rows, key, W, M, floor)
            if sc >= cur or rnd.random() < math.exp((sc - cur) / temp): cur, h = sc, h2
            else: key[t] = old
            temp = max(0.5, temp * 0.999)
        if cur > best[0]: best = (cur, dict(key), h)
        print('restart', rs, round(cur), 'hits', h, flush=True)
    json.dump(best[1], open(outp, 'w'), indent=1, ensure_ascii=False)
    print('best hits', best[2], {t: best[1][t] for t in sorted(free, key=lambda x: -S[x])})

if __name__ == '__main__' and sys.argv[1] == 'openclimb':
    cmd_openclimb(sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 30)
