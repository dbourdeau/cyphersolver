"""Control: does the ciphertext alone give the key? The word spaces (cipher a) are left out and the 25 other signs are
annealed against the plain letters with the repository's Spanish 4-gram model; best of 12 random starts. Then the same on
12 shuffled texts, and the published key is compared with 100,000 random keys.
    python targets/colombia1824/control.py
Made after the key was known: a check, not the way the key was found. The search does not use the key."""
import math, pathlib, random, sys
import numpy as np
D = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(D), str(D.parents[1])]
import replay
from lang import lm
M = lm.load('es-modern', order=4, spaces=False)      # keeps v apart from u and j apart from i
K = replay.key()
AB = 'abcdefghijklmnopqrstuvwxyz'
runs = [[u for w in ws for u, _ in w] for _, ws in replay.mechanical()]
SIGNS = sorted({u for r in runs for u in r})
N = {c: int(M.encode(c)[0]) for c in AB}


def grams(runs):
    return np.array([[SIGNS.index(x) for x in r[i:i + 4]] for r in runs for i in range(len(r) - 3)])


def score(perm, G):
    v = perm[G]
    return float(T[v[:, 0], v[:, 1], v[:, 2], v[:, 3]].mean())


T = M.lp.reshape(M.A, M.A, M.A, M.A)


def anneal(G, rng, iters=30000):
    p = np.array(rng.sample([N[c] for c in AB], len(AB))); s = score(p, G); best, bp = s, p.copy()
    for i in range(iters):
        t = 0.12 * (1 - i / iters) + 0.002
        a, b = rng.sample(range(len(AB)), 2)
        p[a], p[b] = p[b], p[a]; n = score(p, G)
        if n >= s or rng.random() < math.exp((n - s) / t):
            s = n
            if s > best: best, bp = s, p.copy()
        else:
            p[a], p[b] = p[b], p[a]
    return best, bp


def compare(p):
    inv = {v: c for c, v in N.items()}; flat = [x for r in runs for x in r]
    good = [x for x in SIGNS if K.get(x) and N.get(K[x]) == p[SIGNS.index(x)]]
    return len(good), sum(x in good for x in flat) / len(flat), {x: inv[p[SIGNS.index(x)]] for x in SIGNS}


if __name__ == '__main__':
    rng = random.Random(1824); G = grams(runs)
    res = sorted((anneal(G, rng) for _ in range(12)), key=lambda r: -r[0])
    n, share, m = compare(res[0][1])
    print(f'{sum(map(len, runs))} signs, {len(SIGNS)} kinds; best of 12 starts {res[0][0]:.3f} per 4-gram; starts within 0.01 of it: '
          f'{sum(r[0] > res[0][0] - .01 for r in res)}')
    print(f'agrees with key.tsv on {n} of {sum(1 for x in SIGNS if K.get(x))} signs = {share:.1%} of the text'); print(m)
    sh = []
    for _ in range(12):
        flat = [x for r in runs for x in r]; rng.shuffle(flat); it = iter(flat)
        R = [[next(it) for _ in r] for r in runs]
        sh.append(max(anneal(grams(R), rng, 15000)[0] for _ in range(2)))
    print(f'shuffled texts: best {max(sh):.3f}, mean {sum(sh)/len(sh):.3f}')
    first = lambda x: (K.get(x) or 'z')[0].replace('ñ', 'n')       # c = ll scored as l, g (open) as z
    real = score(np.array([N[first(x)] for x in SIGNS]), G)
    top = max(score(np.array(rng.sample(list(N.values()), len(SIGNS))), G) for _ in range(100000))
    print(f'key.tsv {real:.3f}; best of 100,000 random keys {top:.3f}')
