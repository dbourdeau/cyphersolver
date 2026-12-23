"""gloss_test.py KEY TRANSCRIPTIONS_DIR GLOSS_TSV [n_null=1000] [seed=1718]

Held-out check of the N1 decode (Kirchmann, 3 Jan 1717, frames 0059R-0062R) against the interlinear glosses of the time.
Written and frozen 18 Dec 2026 before any gloss was transcribed for this test.

GLOSS_TSV columns: gloss_id, page (e.g. 0060L), runs (run numbers of the settled transcription the gloss sits over,
comma-separated), text (the gloss letters as written; '?' = an unreadable letter), kind (letter | name | clear), notes.
Only kind=letter glosses enter the score (a gloss over letter cipher); name glosses are listed apart; clear = a gloss
that is clear text, not a decipherment (e.g. a word the copyist added), listed apart.

Score: for each letter gloss, the gloss letters (accents off, j->i, v->u, letters only; '?' splits the gloss) are
matched with difflib against the decode of the runs it sits over (key with its cancel rule, name values kept as
letters, unreadable groups as breaks); letters in matching blocks of 3 or more count. Score = matched / all gloss
letters. Null: the same score under 1,000 keys with the letter values shuffled (plain among plain, struck among
struck; names unchanged), seed 1718. Pass mark (fixed before reading the glosses): score >= 0.80 and above every null.
"""
import csv, difflib, random, sys, unicodedata
from pathlib import Path

def rows(p):
    return list(csv.DictReader((l for l in open(p, encoding='utf-8') if not l.startswith('#')), delimiter='\t'))

def load_key(p):
    plain, struck = {}, {}
    for line in open(p, encoding='utf-8'):
        if line.startswith('#') or line.startswith('number'): continue
        n, form, val = line.rstrip('\n').split('\t')[:3]
        (struck if form == 'struck' else plain)[int(n)] = val
    return plain, struck

def decode_tokens(toks, plain, struck):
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

def dec_string(toks, plain, struck):
    parts, cur = [], ''
    for v in decode_tokens(toks, plain, struck):
        if v == '?':
            if cur: parts.append(cur); cur = ''
        elif v.startswith('['): cur += v.strip('[]')
        else: cur += v
    if cur: parts.append(cur)
    return '|'.join(norm(p) for p in parts)

def gloss_parts(text):
    return [norm(p) for p in text.split('?') if norm(p)]

def score(glosses, runs_by_page, plain, struck):
    m = tot = 0; per = []
    for g in glosses:
        toks = [t for r in g['runs'].split(',') for t in runs_by_page[g['page']][r.strip()]]
        dec = dec_string(toks, plain, struck)
        gm = gt = 0
        for part in gloss_parts(g['text']):
            sm = difflib.SequenceMatcher(a=part, b=dec, autojunk=False)
            gm += sum(b.size for b in sm.get_matching_blocks() if b.size >= 3); gt += len(part)
        m += gm; tot += gt; per.append((g['gloss_id'], gm, gt, dec))
    return (m / tot if tot else 0.0), m, tot, per

def shuffled(plain, struck, rng):
    pl = [n for n, v in plain.items() if not v.startswith('[')]; st = [n for n, v in struck.items() if not v.startswith('[')]
    p2, s2 = dict(plain), dict(struck)
    v = [plain[n] for n in pl]; rng.shuffle(v); p2.update(zip(pl, v))
    v = [struck[n] for n in st]; rng.shuffle(v); s2.update(zip(st, v))
    return p2, s2

def main():
    key, tdir, gfile = sys.argv[1:4]
    nnull = int(sys.argv[4]) if len(sys.argv) > 4 else 1000
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1718
    plain, struck = load_key(key)
    G = rows(gfile)
    runs_by_page = {}
    for p in {g['page'] for g in G}:
        runs_by_page[p] = {r['run_no']: r['numbers'].split() for r in rows(Path(tdir) / f'{p}_settled.tsv')}
    letter = [g for g in G if g['kind'] == 'letter']
    real, m, tot, per = score(letter, runs_by_page, plain, struck)
    rng = random.Random(seed)
    nulls = [score(letter, runs_by_page, *shuffled(plain, struck, rng))[0] for _ in range(nnull)]
    for gid, gm, gt, dec in per:
        g = next(x for x in letter if x['gloss_id'] == gid)
        print(f'{gid}\t{g["page"]}\trun {g["runs"]}\t{gm}/{gt}\tgloss={g["text"]}\tdecode={dec}')
    for g in G:
        if g['kind'] != 'letter': print(f'{g["gloss_id"]}\t{g["page"]}\trun {g["runs"]}\t{g["kind"]} (not scored)\tgloss={g["text"]}')
    ok = real >= 0.80 and real > max(nulls)
    print(f'SCORE {real:.4f} ({m}/{tot} gloss letters, {len(letter)} letter glosses); null max {max(nulls):.4f}, '
          f'null mean {sum(nulls)/len(nulls):.4f} ({nnull} shuffled keys, seed {seed}); pass mark 0.80 and above every null: '
          f'{"PASS" if ok else "MISS"}')

if __name__ == '__main__':
    main()
