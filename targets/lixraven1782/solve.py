"""Find the key from the cipher alone, with controls. Needs numpy and a plain text file of Dutch (any large text of the time; not included).

  python targets/lixraven1782/solve.py DUTCH.txt

The search gives each sign one plain letter, no letter twice, and climbs from random keys by swapping, on 4-letter statistics of DUTCH.txt (word
divisions included). key.tsv is read only afterwards, to compare.
  A  40 random starts on the whole letter
  B  the same on 20 copies with the signs shuffled (word lengths kept)
  C  the key from the first half of the words only; the second half decoded with it, against 200 keys with the values shuffled
The figures in NOTES.md come from the first transcription, before it was settled, and from 71 million letters of two other archives."""
import collections, pathlib, random, re, sys, unicodedata
from multiprocessing import Pool
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import decode as d
AZ = 'abcdefghijklmnopqrstuvwxyz'


def model(path):
    t = unicodedata.normalize('NFD', open(path, encoding='utf-8', errors='replace').read().lower())
    t = re.sub('[^a-z]+', ' ', ''.join(c for c in t if unicodedata.category(c) != 'Mn')).replace('ij', 'y')
    v = np.frombuffer(t.encode(), dtype=np.uint8).astype(np.int64); v = np.where(v == 32, 0, v - 96)
    n = np.bincount(v[:-3] * 19683 + v[1:-2] * 729 + v[2:-1] * 27 + v[3:], minlength=27 ** 4).astype(float)
    ctx = n.reshape(-1, 27).sum(1, keepdims=True)
    return np.log10((n.reshape(-1, 27) + 0.02) / (ctx + 0.54)).ravel(), {w for w, c in collections.Counter(t.split()).items() if c >= 8}


def init(m):
    global L
    L = m


def encode(words):
    s = sorted(set(''.join(words))); a = [0]
    for w in words:
        a += [s.index(c) + 1 for c in w] + [0]
    return s, np.array(a)


def climb(job):
    a, n, seed = job; r = random.Random(seed); p = list(range(1, 27)); r.shuffle(p); p = np.array([0] + p)
    pairs = [(i, j) for i in range(1, n + 1) for j in range(i + 1, 27)]

    def score(p):
        v = p[a]; return L[v[:-3] * 19683 + v[1:-2] * 729 + v[2:-1] * 27 + v[3:]].sum()

    def run(p, cur):
        better = True
        while better:
            better = False; r.shuffle(pairs)
            for i, j in pairs:
                p[i], p[j] = p[j], p[i]; s = score(p)
                if s > cur + 1e-6: cur = s; better = True
                else: p[i], p[j] = p[j], p[i]
        return p, cur
    p, cur = run(p, score(p))
    for _ in range(15):
        q = p.copy()
        for _ in range(4):
            i, j = r.randint(1, n), r.randint(1, 26); q[i], q[j] = q[j], q[i]
        q, s = run(q, score(q))
        if s > cur: p, cur = q, s
    return cur / (len(a) - 3), p


def best(pool, words, seeds):
    s, a = encode(words); res = sorted(pool.map(climb, [(a, len(s), x) for x in seeds], chunksize=4), key=lambda x: -x[0])
    return res[0][0], {c: AZ[res[0][1][i + 1] - 1] for i, c in enumerate(s)}, sum(x[0] > res[0][0] - 1e-3 for x in res)


if __name__ == '__main__':
    lm, known = model(sys.argv[1]); true = d.key()
    W = [re.sub(r'\{(.)\|.\}', r'\1', w).replace("'", '') for _, w in d.words()]
    dec = lambda k, ws: [''.join(k.get(c, '?') for c in w) for w in ws]
    with Pool(5, init, (lm,)) as pool:
        s, k, n = best(pool, W, range(40))
        print('A: best %.3f, reached by %d of 40 starts; %d of %d signs as in key.tsv' % (s, n, sum(k[c] == true[c] for c in k), len(k)))
        half = len(W) // 2; _, k1, _ = best(pool, W[:half], range(100, 140)); H = W[half:]
        share = lambda k: np.mean([w in known for w in dec(k, H) if len(w) > 2]); r = random.Random(1); null = []
        for _ in range(200):
            v = list(k1.values()); r.shuffle(v); null.append(share(dict(zip(k1, v))))
        print('C: key from the first %d words: %d signs, %d as in key.tsv; second half: %d of %d words the same as with key.tsv; known words %.3f, shuffled keys at most %.3f'
              % (half, len(k1), sum(k1[c] == true[c] for c in k1), sum(a == b for a, b in zip(dec(k1, H), dec(true, H))), len(H), share(k1), max(null)))
        top = []
        for c in range(20):
            q = list(''.join(W)); random.Random(1000 + c).shuffle(q); it = iter(q)
            top.append(best(pool, [''.join(next(it) for _ in w) for w in W], range(c * 1000, c * 1000 + 40))[0])
        print('B: 20 shuffled copies: best %.3f, mean %.3f' % (max(top), np.mean(top)))
