"""Frozen held-out test on p365 (rule in plan/PLAN_v1.md). Each cipher word -> key values ('?' for unkeyed signs).
Score: share of decoded letters covered when each word's decoded string is cut into words of lex_italian.txt
(3+ letters) plus SHORT (two/three-letter words); '?' never covered. Control: 1,000 tables with the key's values
shuffled among its signs (seed 20261205). Pass: real > 99th percentile of shuffles AND real >= 0.40.
Reported without pass role: strict words (no '?', whole word listed), share of signs keyed.
usage: heldout_test.py KEY_FROZEN.tsv p365.tsv lex_italian.txt outdir"""
import csv, sys, os, random
SHORT = set('a e o i et in ad de di da se me te ne ma el il la lo le li gli al del per non che chi con su un una qui fu ha ho e po poi'.split())
def load_key(p): return {r['sign']: r['value'] for r in csv.DictReader(open(p, encoding='utf8'), delimiter='\t')}
def cover(s, W, maxw=16):
    n = len(s); best = [0] * (n + 1)
    for i in range(1, n + 1):
        b = best[i - 1]
        for k in range(1, min(maxw, i) + 1):
            w = s[i - k:i]
            if '?' not in w and (w in W or (len(w) <= 3 and w in SHORT)): b = max(b, best[i - k] + k)
        best[i] = b
    return best[n]
def score(G, key, W):
    cov = tot = 0
    for t in G:
        s = ''.join(key.get(x, '?') for x in t); tot += sum(c != '?' for c in s); cov += cover(s, W)
    return cov / tot if tot else 0.0
if __name__ == '__main__':
    kp, tp, lp, out = sys.argv[1:5]; os.makedirs(out, exist_ok=True)
    key = load_key(kp)
    rows = list(csv.DictReader(open(tp, encoding='utf8'), delimiter='\t')); G = [r['signs'].split() for r in rows]
    W = {w.strip() for w in open(lp, encoding='utf8') if len(w.strip()) >= 3} | {w for w in SHORT if len(w) >= 2}
    real = score(G, key, W)
    rnd = random.Random(20261205); signs = sorted(key); vals = [key[s] for s in signs]; sh = []
    for _ in range(1000):
        v = vals[:]; rnd.shuffle(v); sh.append(score(G, dict(zip(signs, v)), W))
    sh.sort(); p99 = sh[989]
    nsig = sum(len(t) for t in G); keyed = sum(1 for t in G for x in t if x in key)
    strict = 0
    with open(os.path.join(out, 'decoded.tsv'), 'w', encoding='utf8') as f:
        f.write('line\tword\tsigns\tdecoded\n')
        for r, t in zip(rows, G):
            s = ''.join(key.get(x, '?') for x in t)
            if '?' not in s and (s in W or s in SHORT): strict += 1
            f.write('%s\t%s\t%s\t%s\n' % (r['line'], r['word'], r['signs'], s))
    res = {'words': len(G), 'signs': nsig, 'share_keyed': round(keyed / nsig, 3), 'real_score': round(real, 4),
           'shuffled_p99': round(p99, 4), 'shuffled_max': round(sh[-1], 4), 'shuffled_median': round(sh[500], 4),
           'pass': real > p99 and real >= 0.40, 'strict_words': strict}
    open(os.path.join(out, 'RESULT.txt'), 'w').write(''.join('%s\t%s\n' % kv for kv in res.items()))
    print(res)
