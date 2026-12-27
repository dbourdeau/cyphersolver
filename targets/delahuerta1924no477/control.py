"""Could the key be an accident? The same search on the real text and on 40 shuffled copies. Needs numpy; under a minute.
Every score is the mean over the text's four-letter groups. The search is free over all substitutions and knows no word."""
import gzip, json, pathlib, random, re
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


def quads(segs):
    return np.concatenate([np.stack([np.array([ord(c) - 97 for c in s])[i:len(s) - 3 + i] for i in range(4)]) for s in segs], axis=1)


def score(q, k): return float(L[((k[q[0]] * 26 + k[q[1]]) * 26 + k[q[2]]) * 26 + k[q[3]]].mean())


def climb(q, seed, starts):
    r = random.Random(seed); best = (-99, None)
    for _ in range(starts):
        k = np.array(r.sample(range(26), 26)); s = score(q, k); T = .025
        for _ in range(6000):
            i, j = r.sample(range(26), 2); k[i], k[j] = k[j], k[i]; n = score(q, k)
            if n >= s or r.random() < np.exp((n - s) / T): s = n
            else: k[i], k[j] = k[j], k[i]
            T = max(.0006, T * .999)
        if s > best[0]: best = (s, k.copy())
    return best


segs = [re.sub('[^a-z]', '', s) for s in re.split(r'[{][^}]*[}]', ''.join(decode.lines()))]
K = decode.key(); full = ''.join(segs); q = quads(segs)
left = sorted(set('abcdefghijklmnopqrstuvwxyz') - set(K.values()))
stated = np.array([ord(c) - 97 for c in [K.get(chr(97 + i)) or left.pop() for i in range(26)]])
s, k = climb(q, 1, 6)
agree = sum(chr(97 + k[ord(c) - 97]) == K.get(c) for c in full); settled = sum(c in K for c in full)
print(f'key.tsv {score(q, stated):.3f} (the five open letters filled in anyhow)')
print(f'best of the free search {s:.3f}; it gives the value of key.tsv for {agree} of the {settled} letters that have one')
N = []
for z in range(40):
    l = list(full); random.Random(100 + z).shuffle(l); l = ''.join(l); c = []; p = 0
    for x in segs: c.append(l[p:p + len(x)]); p += len(x)
    N.append(climb(quads(c), z, 3)[0])
print(f'40 shuffled copies: best {max(N):.3f}, mean {np.mean(N):.3f}, sd {np.std(N):.3f}')
