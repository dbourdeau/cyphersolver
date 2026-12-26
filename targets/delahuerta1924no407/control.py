"""Could the key be an accident? All 26^4 = 456,976 settings of the four rows, on the real text and on 100 shuffled copies.
Needs numpy; a few seconds. Score = mean over the text's four-letter groups. The hidden and the three-digit groups are left out."""
import gzip, json, pathlib, random
from collections import Counter
import numpy as np
import decode
H = pathlib.Path(__file__).resolve().parent


def model():
    """Four-letter log10 scores of Spanish, from the repository's word list only (short words thinned, telegram style)."""
    W = Counter()
    for w, f in json.load(gzip.open(H.parents[1] / 'lang/lexicons/es.json.gz')).items():
        n = decode.fold(w)
        if n and f > 5: W[n] += f
    ws = list(W); random.seed(1)
    a = np.array([ord(c) - 97 for c in ''.join(random.choices(ws, [W[w] * (.35 if len(w) <= 3 else 1) for w in ws], k=900000))])
    c = np.bincount(((a[:-3] * 26 + a[1:-2]) * 26 + a[2:-1]) * 26 + a[3:], minlength=26 ** 4) + .05
    return np.log10(c / c.sum()).astype(np.float32)


L = model()
G = [g for l in decode.lines() for g in decode.units(l)]


def search(gs):
    v = [(int(g) - 1) % 100 if len(g) == 2 and g != '??' else None for g in gs]
    Q = [v[i:i + 4] for i in range(len(v) - 3) if None not in v[i:i + 4]]
    tot = np.zeros((26,) * 4, np.float32); r = np.arange(26)
    for w in Q:
        rows = sorted({x // 26 for x in w}); grid = dict(zip(rows, np.meshgrid(*[r] * len(rows), indexing='ij'))); i = 0
        for x in w: i = i * 26 + (x % 26 + grid[x // 26]) % 26
        tot += L[i].reshape([26 if b in rows else 1 for b in range(4)])
    return tot / len(Q)


t = search(G); o = np.unravel_index(t.argmax(), t.shape); f = np.sort(t.ravel())[-2:]
print('best setting', ''.join(chr(65 + int(x)) for x in o), f'{f[1]:.3f}; second best {f[0]:.3f}')
ok = [i for i, g in enumerate(G) if len(g) == 2 and g != '??']; N = []
for z in range(100):
    p = [G[i] for i in ok]; random.Random(z).shuffle(p); h = list(G)
    for i, g in zip(ok, p): h[i] = g
    N.append(float(search(h).max()))
print(f'100 shuffled copies: best {max(N):.3f}, mean {np.mean(N):.3f}, sd {np.std(N):.3f}')
