"""Could the second key be an accident? Needs numpy; about a minute.
1. A search over all substitutions on the 13 cipher words, on Spanish letter groups with the word ends known, on the
   real letters and on 60 shuffled copies, with the same effort (30 starts) on each. ll is one sign.
2. Parallel text: the words that the telegram of 6 September gives in its own key, unmended, set letter against letter. How many
   letters can one key satisfy, and how many when the letters are shuffled?
3. Known keys: this key applied to the letter groups of Tolentino's telegram of 3 June 1879 (catalogue 11503)."""
import gzip, json, pathlib, random
from collections import Counter
import numpy as np
import decode
H = pathlib.Path(__file__).resolve().parent


def lexicon():
    W = Counter()
    for w, f in json.load(gzip.open(H.parents[1] / 'lang/lexicons/es.json.gz')).items():
        n = ''.join(c for c in decode.unicodedata.normalize('NFD', w.lower()) if 'a' <= c <= 'z')
        if n and f > 5: W[n] += f
    return W


def model():
    C = np.full(27 ** 4, .02)
    for n, f in lexicon().items():
        v = [26, 26] + [ord(c) - 97 for c in n] + [26]
        for a, b, c, d in zip(v, v[1:], v[2:], v[3:]): C[((a * 27 + b) * 27 + c) * 27 + d] += f if len(n) > 3 else f * .35
    P = C.reshape(-1, 27)
    return np.log10(P / P.sum(1, keepdims=True)).reshape(-1).astype(np.float32)


L = model(); W = [['w' if u == 'll' else u for u in decode.units(w['cipher'])] for w in decode.words('')]   # w does not occur


def quads(ws):
    Q = []
    for w in ws:
        v = [26, 26] + [ord(c) - 97 for c in w] + [26]; Q += zip(v, v[1:], v[2:], v[3:])
    return np.array(Q).T


def score(q, k): return float(L[((k[q[0]] * 27 + k[q[1]]) * 27 + k[q[2]]) * 27 + k[q[3]]].mean())


def climb(q, seed, starts):
    r = random.Random(seed); best = (-99, None)
    for _ in range(starts):
        k = np.array(r.sample(range(26), 26) + [26]); s = score(q, k); T = .06
        for _ in range(5000):
            i, j = r.sample(range(26), 2); k[i], k[j] = k[j], k[i]; n = score(q, k)
            if n >= s or r.random() < np.exp((n - s) / T): s = n
            else: k[i], k[j] = k[j], k[i]
            T = max(.001, T * .9988)
        if s > best[0]: best = (s, k.copy())
    return best


def fit(pairs):
    """The most letter pairs that one single one-for-one key can satisfy (assignment problem)."""
    n = 27; M = Counter(pairs); C = [[-M[a, b] for b in range(n)] for a in range(n)]
    u, v, p, way = [0] * (n + 1), [0] * (n + 1), [0] * (n + 1), [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i; j0 = 0; low = [1e9] * (n + 1); used = [False] * (n + 1)
        while True:
            used[j0] = True; i0 = p[j0]; d = 1e9; j1 = 0
            for j in range(1, n + 1):
                if used[j]: continue
                c = C[i0 - 1][j - 1] - u[i0] - v[j]
                if c < low[j]: low[j] = c; way[j] = j0
                if low[j] < d: d = low[j]; j1 = j
            for j in range(n + 1):
                if used[j]: u[p[j]] += d; v[j] -= d
                else: low[j] -= d
            j0 = j1
            if p[j0] == 0: break
        while j0: p[j0] = p[way[j0]]; j0 = way[j0]
    return -sum(C[p[j] - 1][j - 1] for j in range(1, n + 1))


def parallel(name, table):
    P = [(26 if c == 'll' else ord(c) - 97, 26 if x == 'll' else ord(x) - 97) for c, x in table]
    a, b = [x for x, _ in P], [y for _, y in P]; r = random.Random(1); N = []
    for _ in range(1000): r.shuffle(a); N.append(fit(zip(a, b)))
    print(f'{name}: one key fits {fit(P)} of {len(P)} letters; letters shuffled 1000 times: mean {np.mean(N):.1f}, best {max(N)}')


K = {('w' if c == 'll' else c): ('l' if p == 'll' else p) for c, p in decode.key().items()}; F = [c for w in W for c in w]; q = quads(W)
STARTS = 30
s, k = climb(q, 1, STARTS)
print(f'{len(F)} signs. Best of the free search {s:.3f}; it gives the value of key.tsv for {sum(chr(97 + k[ord(c) - 97]) == K[c] for c in F)}:', ' '.join(''.join(chr(97 + k[ord(c) - 97]) for c in w) for w in W))
N = []
for z in range(60):
    l = F[:]; random.Random(100 + z).shuffle(l); c = []; p = 0
    for w in W: c.append(l[p:p + len(w)]); p += len(w)
    N.append(climb(quads(c), z, STARTS)[0])
print(f'60 shuffled copies ({STARTS} starts each, as on the real letters): best {max(N):.3f}, mean {np.mean(N):.3f}, sd {np.std(N):.3f}')
P = {'rogto': 'carfa', 'ioas': 'sale', 'bococo': 'ma?nla', 'reglcsa': 'coronel', 'goggo': 'parra', 'ispogortec': 'senaracion', 'o': 'p', 'sio': 'asa'}
parallel('21 September against 6 September', [p for c, x in P.items() for p in zip(c, x) if p[1] != '?'])
print('Catalogue 11503 (3 June 1879), letter groups joksgs pljlxge gsgav under this key:', ' '.join(''.join(decode.key().get(c, '?') for c in w) for w in 'joksgs pljlxge gsgav'.split()))
