"""Fit the key on the glossed runs of images 50 and 52 only (image 51 is held out). Standard library, no random numbers.
Hard EM: each run's signs are aligned in order with its gloss letters (a gloss letter or a sign may stay unmatched);
a sign's value is the letter it is matched with most often. Writes key_frozen.tsv."""
import math, sys
from collections import Counter, defaultdict
from common import HERE, runs
def fit(data, rounds=30):
    alpha = sorted({c for _, g in data for c in g}); P = defaultdict(Counter)
    for s, g in data:                                  # start: relative position in the run
        for i, x in enumerate(s):
            for j, c in enumerate(g):
                P[x][c] += math.exp(-abs(i / len(s) - j / len(g)) * len(s) / 1.5)
    prev = None
    for _ in range(rounds):
        tot = {x: sum(P[x].values()) for x in P}
        lp = lambda x, c: math.log((P[x][c] + .05) / (tot.get(x, 0) + .05 * len(alpha)))
        N, pairs = defaultdict(Counter), []
        for r, (s, g) in enumerate(data):
            for i, j in align(s, g, lp): N[s[i]][g[j]] += 1; pairs.append((r, i, j))
        P = N
        if pairs == prev: break
        prev = pairs
    return P
def align(s, g, lp, gs=-4.0, gg=-2.0):
    n, m = len(s), len(g); D = [[0.0] * (m + 1) for _ in range(n + 1)]; B = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        for j in range(m + 1):
            if not i and not j: continue
            o = []
            if i and j: o.append((D[i-1][j-1] + lp(s[i-1], g[j-1]), 2))
            if i: o.append((D[i-1][j] + gs, 1))
            if j: o.append((D[i][j-1] + gg, 0))
            D[i][j], B[i][j] = max(o)
    i, j, out = n, m, []
    while i or j:
        b = B[i][j]
        if b == 2: i -= 1; j -= 1; out.append((i, j))
        elif b == 1: i -= 1
        else: j -= 1
    return out[::-1]
if __name__ == '__main__':
    train = [(s, g) for _, refs, s, g in runs() if refs[0][:2] != '51']
    P = fit(train); n = Counter(x for s, _ in train for x in s)
    key = lambda x: (not x.isdigit(), int(x) if x.isdigit() else 0, x)
    out = ['sign\tvalue\tmatched\tseen\tall matches']
    for x in sorted(n, key=key):
        top = sorted(P[x].items(), key=lambda t: (-t[1], t[0]))
        out.append(f"{x}\t{top[0][0] if top else '?'}\t{top[0][1] if top else 0}\t{n[x]}\t{' '.join(f'{c}:{k}' for c, k in top)}")
    (HERE / 'key_frozen.tsv').write_bytes(('\n'.join(out) + '\n').encode('utf-8'))
    print('\n'.join(out)); print(len(train), 'runs,', sum(n.values()), 'signs')
