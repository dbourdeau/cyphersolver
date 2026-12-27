"""Tests of the key. Needs numpy; about a minute. Every score is the mean log10 over the text's four-letter groups,
from a model of Spanish built from the repository's word list only.

1. The key telegram: key.tsv against the receiver's pencil letters of 16 June as transcribed (key_telegram.txt); one pencil
   letter, over S of LKSWO, is loosely written (o or p) and is transcribed o.
2. No. 463 under key.tsv against 1,000 shuffles of its own letters under the same key, and 1,000 random reciprocal keys.
3. No. 463 alone: a free search over all reciprocal keys (13 pairs), on the real letters and on 40 shuffled copies,
   with the same effort. The search is first tried on 10 planted texts enciphered with random reciprocal keys."""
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
    return np.log10(c / c.sum()).astype(np.float32), ws, W


L, WS, WF = model()


def quads(segs):
    return np.concatenate([np.stack([np.array([ord(c) - 97 for c in s])[i:len(s) - 3 + i] for i in range(4)]) for s in segs if len(s) > 3], axis=1)


def score(q, k): return float(L[((k[q[0]] * 26 + k[q[1]]) * 26 + k[q[2]]) * 26 + k[q[3]]].mean())


def rand_inv(r):
    x = r.sample(range(26), 26); k = np.zeros(26, int)
    for i in range(0, 26, 2): k[x[i]], k[x[i + 1]] = x[i + 1], x[i]
    return k


def climb(q, seed, starts, steps=6000):
    """Simulated annealing over reciprocal keys: a move re-pairs two pairs."""
    r = random.Random(seed); best = (-99, None)
    for _ in range(starts):
        k = rand_inv(r); s = score(q, k); T = .03
        for _ in range(steps):
            a = r.randrange(26); c = r.randrange(26); b = k[a]
            if c == a or c == b: continue
            d = k[c]; old = k.copy()
            if r.random() < .5: k[a], k[c], k[b], k[d] = c, a, d, b
            else: k[a], k[d], k[b], k[c] = d, a, c, b
            n = score(q, k)
            if n >= s or r.random() < np.exp((n - s) / T): s = n
            else: k = old
            T = max(.0006, T * .999)
        if s > best[0]: best = (s, k.copy())
    return best


K = decode.key(); KA = np.array([ord(K[chr(97 + i)]) - 97 for i in range(26)])
# 1. the key telegram
cipher, pencil = [], []
for l in decode.text('key_telegram.txt').splitlines():
    if l.startswith('#'): continue
    if l.startswith('pencil:'): pencil.append(re.sub('[^a-z]', '', l[7:].split('(')[0]))
    else: cipher.append(re.sub('[^a-z]', '', ' '.join(g for g in l.replace('/', ' ').split() if len(g) in (3, 5, 7) and g not in ('SUYO', 'AYER', 'MISMO', 'OPINA', 'PARA', 'VER', 'EVITAR', 'SALUDOS')).lower()))
c, p = ''.join(cipher), ''.join(pencil)
assert len(c) == len(p), (len(c), len(p))
m = sum(K[x] == y for x, y in zip(c, p))
print(f'1. key telegram: {len(c)} cipher letters; key.tsv gives the pencil letter as transcribed for {m} of them; '
      f'one (over S of LKSWO) is loosely written, o or p, so {m - 1} of {len(c)} are certain')
# 2. the target under the key
segs = [re.sub('[^a-z]', '', s) for s in re.split(r'[{][^}]*[}]', ''.join(l + ' ' for l in decode.lines()))]
segs = [s for s in segs if s]; full = ''.join(segs); q = quads(segs); real = score(q, KA)
r = random.Random(7); sh = []
for _ in range(1000):
    l = list(full); r.shuffle(l); l = ''.join(l); cs = []; i = 0
    for x in segs: cs.append(l[i:i + len(x)]); i += len(x)
    sh.append(score(quads(cs), KA))
rk = [score(q, rand_inv(r)) for _ in range(1000)]
print(f'2. no. 463 under key.tsv {real:.3f}; 1,000 shuffles under the same key: best {max(sh):.3f}, mean {np.mean(sh):.3f}, sd {np.std(sh):.3f}; '
      f'1,000 random reciprocal keys: best {max(rk):.3f}, mean {np.mean(rk):.3f}')
# 3. plants, then the real text and shuffled copies
rec = []
for z in range(10):
    rr = random.Random(500 + z); t = ''
    while len(t) < len(full): t += rr.choices(WS, [WF[w] for w in WS])[0]
    t = t[:len(full)]; kp = rand_inv(rr); ct = ''.join(chr(97 + kp[ord(x) - 97]) for x in t)
    cs = []; i = 0
    for x in segs: cs.append(ct[i:i + len(x)]); i += len(x)
    s, k = climb(quads(cs), z, 4)
    rec.append(sum(chr(97 + k[ord(x) - 97]) == y for x, y in zip(ct, t)))
print(f'3a. plants (word-list text, {len(full)} letters, random reciprocal keys): letters recovered {sorted(rec)} of {len(full)}')
s, k = climb(q, 1, 4)
out = ''.join(chr(97 + k[ord(x) - 97]) for x in full)
print(f'3b. free search on no. 463: {s:.3f} {out}; it gives the value of key.tsv for {sum(chr(97 + k[ord(x) - 97]) == K[x] for x in full)} of {len(full)} letters')
N = []
for z in range(40):
    l = list(full); random.Random(100 + z).shuffle(l); l = ''.join(l); cs = []; i = 0
    for x in segs: cs.append(l[i:i + len(x)]); i += len(x)
    N.append(climb(quads(cs), z, 4)[0])
print(f'3c. 40 shuffled copies, same search: best {max(N):.3f}, mean {np.mean(N):.3f}, sd {np.std(N):.3f}')
