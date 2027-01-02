"""Control: does the ciphertext alone give the key? The signs are annealed against the plain letters with the repository's
Spanish 4-gram model (word spaces as printed); best of 8 random starts. Then the same on 6 texts with the letters shuffled.
    python targets/pezuela1818/control.py
Made after the decipherment printed under the cipher had been seen: a check, not a blind solution. The search uses neither
the key nor that decipherment; the key is opened only to compare."""
import math, pathlib, random, re, sys
import numpy as np
D = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(D), str(D.parents[1])]
import replay
from lang import lm
M = lm.load('es-modern', order=4, spaces=True)
T = M.lp.reshape((M.A,) * 4)
AB = 'abcdefghijklmnopqrstuvwxyz'
N = [int(M.encode(c)[0]) for c in AB]
SPACE = int(M.encode('a b')[1])
TEXT = ' '.join(replay.words())
S = sorted(set(TEXT) - {' '})


def grams(text):
    ix = np.array([S.index(c) if c != ' ' else len(S) for c in text])
    return np.stack([ix[i:len(ix) - 3 + i] for i in range(4)], 1)


def score(p, G):
    v = np.append(p[:len(S)], SPACE)[G]
    return float(T[v[:, 0], v[:, 1], v[:, 2], v[:, 3]].mean())


def anneal(G, rng, iters=40000):
    p = np.array(rng.sample(N, 26)); s = score(p, G); best = (s, p.copy())
    for i in range(iters):
        t = .1 * (1 - i / iters) + .002
        a, b = rng.sample(range(26), 2)
        p[a], p[b] = p[b], p[a]; n = score(p, G)
        if n >= s or rng.random() < math.exp((n - s) / t):
            s = n
            if s > best[0]: best = (s, p.copy())
        else:
            p[a], p[b] = p[b], p[a]
    return best


if __name__ == '__main__':
    rng = random.Random(1818); G = grams(TEXT); inv = dict(zip(N, AB)); K = replay.key()
    R = sorted((anneal(G, rng) for _ in range(8)), key=lambda r: -r[0])
    keys = [{c: inv[r[1][i]] for i, c in enumerate(S)} for r in R]
    print(f'{len(TEXT.replace(" ", ""))} letters, {len(TEXT.split())} words, {len(S)} signs; best score {R[0][0]:.3f} per 4-gram; '
          f'starts that reach the same key: {sum(k == keys[0] for k in keys)} of {len(keys)}')
    diff = {c: (v, K[c]) for c, v in keys[0].items() if K[c] != v}
    print('signs where the search and key.tsv differ:', diff or 'none')
    at = [i for i, c in enumerate(TEXT) if c != ' ']; worst = []
    for _ in range(6):
        y = [TEXT[i] for i in at]; rng.shuffle(y); x = list(TEXT)
        for i, c in zip(at, y): x[i] = c
        worst.append(max(anneal(grams(''.join(x)), rng, 20000)[0] for _ in range(2)))
    print(f'shuffled letters, best of 6 texts: {max(worst):.3f}')
