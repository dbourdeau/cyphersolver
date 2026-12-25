"""Held-out test: key_frozen.tsv (fitted on images 50 and 52) decrypts the runs of image 51; the result is compared with
the period gloss of image 51. Two controls, fixed seed. Standard library only."""
import random, sys
from common import runs, load_key, nkey
from fit_key import fit
sys.stdout.reconfigure(encoding='utf-8')
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j-1] + (x != y)))
        p = q
    return p[-1]
def score(k, data):
    """1 - (summed edit distance to the gloss / summed gloss length)"""
    return 1 - sum(lev([k.get(x, '?') for x in s], g) for s, g in data) / sum(len(g) for _, g in data)
R = runs(); train = [(s, g) for _, r, s, g in R if r[0][:2] != '51']; test = [(i, s, g) for i, r, s, g in R if r[0][:2] == '51']
k = nkey(load_key('key_frozen.tsv')); td = [(s, g) for _, s, g in test]
for i, s, g in test:
    d = ''.join(k.get(x, '?') for x in s); print(f'{i}  key   {d}\n     gloss {g}   edit distance {lev(d, g)}')
n = sum(len(s) for s, _ in td); miss = [x for s, _ in td for x in s if x not in k]
print(f'\nheld-out signs {n}; not in the frozen key {len(miss)} ({sorted(set(miss))})')
real = score(k, td); print(f'real key: {real:.3f}')
rng = random.Random(1657); ks = sorted(k); c1 = []
for _ in range(1000):
    v = [k[x] for x in ks]; rng.shuffle(v); c1.append(score(dict(zip(ks, v)), td))
print(f'control 1, values shuffled among signs, 1000: mean {sum(c1)/1000:.3f}, best {max(c1):.3f}, >= real {sum(c >= real for c in c1)}')
c2 = []
for _ in range(100):
    g = [x for _, x in train]; rng.shuffle(g)
    P = fit([(s, h) for (s, _), h in zip(train, g)])
    kk = {x: min(P[x], key=lambda c: (-P[x][c], c)) for x in P if P[x]}; c2.append(score(kk, td))
print(f'control 2, key refitted on training glosses shuffled among runs, 100: mean {sum(c2)/100:.3f}, best {max(c2):.3f}, >= real {sum(c >= real for c in c2)}')
