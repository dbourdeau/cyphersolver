"""Could the first key be an accident? Needs numpy; about a minute.
1. A search over all substitutions, on Spanish four-letter groups, on the real letters and on 40 shuffled copies, with
   the same effort (12 starts) on each.
2. Parallel text: the words that the telegram of 21 September (other key, or in clear) gives for that of 6 September,
   as the other key gives them, unmended; then the clear words of 21 September alone, which owe nothing to either key;
   and three words that Tolentino's printed clear telegram of 13 September shares with that of 14 September.
   Set letter against letter: how many letters can one key satisfy, and how many when the letters are shuffled?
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
    W = lexicon(); ws = list(W); random.seed(1)
    a = np.array([ord(c) - 97 for c in ''.join(random.choices(ws, [W[w] * (.15 if len(w) <= 3 else 1) for w in ws], k=2000000))])
    c = np.bincount(((a[:-3] * 26 + a[1:-2]) * 26 + a[2:-1]) * 26 + a[3:], minlength=26 ** 4) + .05
    return np.log10(c / c.sum()).astype(np.float32)


L = model()


def quads(s):
    v = np.array([ord(c) - 97 for c in s]); return np.stack([v[i:len(v) - 3 + i] for i in range(4)])


def score(q, k): return float(L[((k[q[0]] * 26 + k[q[1]]) * 26 + k[q[2]]) * 26 + k[q[3]]].mean())


def climb(q, seed, starts):
    r = random.Random(seed); best = (-99, None)
    for _ in range(starts):
        k = np.array(r.sample(range(26), 26)); s = score(q, k); T = .03
        for _ in range(6000):
            i, j = r.sample(range(26), 2); k[i], k[j] = k[j], k[i]; n = score(q, k)
            if n >= s or r.random() < np.exp((n - s) / T): s = n
            else: k[i], k[j] = k[j], k[i]
            T = max(.0006, T * .999)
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


K = decode.key(); F = ''.join(c for d in ('_0914', '_0906') for c in decode.units(decode.body(d)) if c.isalpha()); q = quads(F)
STARTS = 12
s, k = climb(q, 1, STARTS); known = sum(c in K for c in F)
print(f'{len(F)} letters. Best of the free search {s:.3f}; it gives the value of key.tsv for {sum(chr(97 + k[ord(c) - 97]) == K.get(c) for c in F)} of {known}')
N = []
for z in range(40):
    l = list(F); random.Random(100 + z).shuffle(l); N.append(climb(quads(l), z, STARTS)[0])
print(f'40 shuffled copies ({STARTS} starts each, as on the real letters): best {max(N):.3f}, mean {np.mean(N):.3f}, sd {np.std(N):.3f}')
TESTS = {'6 September against 21 September': 'mlotl=carta glrk=sale ulperl=manana mbobekr=corvnel gbrfmfdl=solicita gkelolmfbe=separacton lmmkhka=accedia lokdkemfde=pretencion a=a lgl=esa fegdlemfe=instancia',
         '6 September against the clear words of 21 September only': 'gbrfmfdl=solicita lmmkhka=accedia lokdkemfde=pretencion fegdlemfe=instancia',
         '14 September against the printed telegram of 13 September': 'okgdbg=restos akogtuike=persiguen dolesinctclh=tranquilidad'}
for name, t in TESTS.items(): parallel(name, [p for w in t.split() for p in zip(*w.split('='))])
print('Catalogue 11503 (3 June 1879), letter groups joksgs pljlxge gsgav under this key:', ' '.join(''.join(K.get(c, '?') for c in w) for w in 'joksgs pljlxge gsgav'.split()))
