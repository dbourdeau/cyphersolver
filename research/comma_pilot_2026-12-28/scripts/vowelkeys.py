"""Vowel ciphers of every kind in badly read lines: vowels replaced by the letter 1, 2 or 3 places on or back, or by one another in a cycle.
Letter-model gain as in garbled.py; 13 random sets of five consonants are the control. Written after Latin 3719 f. 109r (vowel+2) was
missed by the vowel+1 searches. usage: python -X utf8 vowelkeys.py file.jsonl vocab_dir out.tsv [workers]"""
import sys, os, json, time, random
import numpy as np
from numba import njit
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
from core import NL, OTHER, wdf
A = core.A; V = 'aeiou'; r = random.Random(5); KEYS = {}
for k in (1, 2, 3, -1, -2, -3): KEYS['vowel%+d' % k] = {A[(A.index(v) + k) % 23]: v for v in V}
for k in (1, 2, 3, 4): KEYS['cycle+%d' % k] = {V[(i + k) % 5]: v for i, v in enumerate(V)}
while len(KEYS) < 23:
    c = r.sample([x for x in A if x not in V], 5)
    if not any(sum(a == b for a, b in zip(c, q)) > 1 for q in KEYS.values()): KEYS['control%d' % len(KEYS)] = dict(zip(c, V))
NAMES = list(KEYS) + ['reversed']
D = np.tile(np.arange(26, dtype=np.uint8), (24, 1))
for q, k in enumerate(KEYS.values()):
    for c, v in k.items(): D[q, core.IX[c]] = core.IX[v]


@njit(cache=True)
def run(x, df, lp, D, out, minl):
    n = len(x); s = 0; m = 0; W = np.zeros((400, 2), np.int64); lg = np.zeros(24, np.float32)
    while s < n:
        e = s
        while e < n and x[e] != NL: e += 1
        nw = 0; L = 0; al = 0; i = s
        while i < e:
            if x[i] == 0: i += 1; continue
            j = i
            while j < e and x[j]: j += 1
            al += j - i
            if 3 <= j - i <= 24 and nw < 400 and wdf(x, i, j, df) <= 8:
                W[nw, 0] = i; W[nw, 1] = j; nw += 1; L += j - i
            i = j
        if L >= minl and 2 * L >= al:
            raw = 0.0
            lg[:] = 0; nt = 0
            for w in range(nw):
                i0 = W[w, 0]; j0 = W[w, 1]
                a = 0; b = 0
                for i in range(i0, j0 + 1):
                    c = x[i] if i < j0 else 0
                    raw += lp[(a * 25 + b) * 25 + c]; nt += 1; a, b = b, c
                for k in range(24):
                    a = 0; b = 0
                    for i in range(j0 - i0 + 1):
                        c = 0 if i == j0 - i0 else (x[j0 - 1 - i] if k == 23 else D[k, x[i0 + i]])
                        lg[k] += lp[(a * 25 + b) * 25 + c]; a, b = b, c
            for k in range(24):
                g = lg[k] - raw
                if g > 9 and g / nt > 0.5 and lg[k] / nt > -3.1:
                    if m < len(out):
                        out[m, 0] = s; out[m, 1] = e; out[m, 2] = k; out[m, 3] = int(100 * g); out[m, 4] = int(100 * lg[k] / nt)
                    m += 1
        s = e + 1
    return m


def work(a):
    path, vd, lo, hi = a; df = np.load(os.path.join(vd, 'df.npy'), mmap_mode='r'); lp = np.load(os.path.join(vd, 'lp.npy')); out = np.zeros((100000, 5), np.int64); R = []
    with open(path, 'rb') as f:
        if lo: f.seek(lo - 1); f.readline()
        while f.tell() < hi:
            o = f.tell()
            try: j = json.loads(f.readline())
            except ValueError: continue
            for part in ('text', 'margins'):
                t = j.get(part) or ''
                if not t: continue
                x = core.enc(t); nl = np.flatnonzero(x == NL)
                for s, e, k, g, d in out[:min(run(x, df, lp, D, out, 8), len(out))].tolist():
                    u = t[s:e]; p = u[::-1] if k == 23 else ''.join(core.A[D[k, c] - 1] if 1 <= c <= 23 else h for c, h in zip(x[s:e].tolist(), u))
                    R.append((g / 100, d / 100, NAMES[k], j.get('shelfmark', ''), j.get('notBefore', ''), part[0], int(np.searchsorted(nl, s)), u, p))
    return R


if __name__ == '__main__':
    path, vd, of = sys.argv[1:4]; n = int(sys.argv[4]) if len(sys.argv) > 4 else 4; t0 = time.time(); size = os.path.getsize(path); N = n * 6
    with Pool(n) as p: R = sum(p.map(work, [(path, vd, size * i // N, size * (i + 1) // N) for i in range(N)], chunksize=1), [])
    R.sort(key=lambda r: -r[0])
    with open(of, 'w', encoding='utf8') as f:
        for r in R: f.write('\t'.join(str(c).replace('\t', ' ') for c in r) + '\n')
    c = {}
    for r in R:
        if r[0] >= 16: c[r[2]] = c.get(r[2], 0) + 1
    print(os.path.basename(path), len(R), 'rows', c, round(time.time() - t0), 's')
