"""Key-anchored monotone alignment of one letter's cipher groups to its translation, then code-by-code comparison.
Usage: python3 -I anchored_align.py KEY.tsv PAIRS.json OUT_PREFIX [PKEY]
Each group emits 0-4 letters of the translation. Score of a segment for a code: log PKEY (default 0.6) if it equals
the key value (null = empty segment); otherwise log((1-PKEY) * lenprior) as in em_align2.py; codes not in the key
use lenprior alone. The best monotone path is found by dynamic programming. Writes OUT_PREFIX_viterbi.tsv
(code, segment, key value) and OUT_PREFIX_codes.tsv (per code: n, key value, groups whose segment equals it,
majority segment and its count, verdict) and prints a summary.
Verdict per code: agree = majority segment equals the key value; conflict = majority differs; new = not in key."""
import sys, json, math, collections
key = {}
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    c, v = (l.rstrip('\n').split('\t') + [''])[:2]; key[c] = v
pairs = json.load(open(sys.argv[2])); out = sys.argv[3]; PK = float(sys.argv[4]) if len(sys.argv) > 4 else 0.6
P0 = 0.2
def lenprior(l): return P0 if l == 0 else ([0, .25, .35, .25, .12][l]) / (26 ** (l - 1))
def score(c, s):
    if c in key:
        return math.log(PK) if s == key[c] else math.log((1 - PK) * lenprior(len(s)))
    return math.log(lenprior(len(s)))
rows = []
for pr in pairs:
    T, P = pr['tokens'], pr['plain']; n, m = len(T), len(P); NEG = -1e18
    best = [[NEG] * (m + 1) for _ in range(n + 1)]; back = [[0] * (m + 1) for _ in range(n + 1)]
    best[0][0] = 0.0
    for i in range(n):
        c = T[i]; bi = best[i]; bn = best[i + 1]; kn = back[i + 1]
        for j in range(m + 1):
            b = bi[j]
            if b == NEG: continue
            for l in range(0, 5):
                if j + l > m: break
                v = b + score(c, P[j:j + l])
                if v > bn[j + l]: bn[j + l] = v; kn[j + l] = l
    j = m; seg = []
    for i in range(n, 0, -1):
        l = back[i][j]; seg.append((T[i - 1], P[j - l:j])); j -= l
    seg.reverse(); rows += seg
with open(out + '_viterbi.tsv', 'w') as f:
    for c, s in rows: f.write(f'{c}\t{s}\t{key.get(c, "[new]")}\n')
d = collections.defaultdict(collections.Counter)
for c, s in rows: d[c][s] += 1
tot = collections.Counter(); grp = collections.Counter(); hits = 0; keyed = 0
with open(out + '_codes.tsv', 'w') as f:
    f.write('code\tn\tkey_value\tn_equal_key\tmajority\tn_majority\tverdict\n')
    for c in sorted(d, key=lambda c: -sum(d[c].values())):
        n = sum(d[c].values()); (mv, mk) = d[c].most_common(1)[0]
        if c not in key: verdict = 'new'
        else:
            keyed += n; hits += d[c][key[c]]
            verdict = 'agree' if d[c][key[c]] >= mk else 'conflict'
        tot[verdict] += 1; grp[verdict] += n
        f.write(f'{c}\t{n}\t{key.get(c, "")}\t{d[c][key[c]] if c in key else ""}\t{mv}\t{mk}\t{verdict}\n')
print(f'{out}: groups {len(rows)}; groups of key codes aligned to their key value {hits} of {keyed} ({hits/max(keyed,1):.3f}); '
      + '; '.join(f'{k} {tot[k]} codes / {grp[k]} groups' for k in ('agree', 'conflict', 'new')))
