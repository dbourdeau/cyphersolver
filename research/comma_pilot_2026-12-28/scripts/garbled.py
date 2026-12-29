"""Whole-alphabet ciphers in badly read lines: letter-model gain, over the words of a line that no other book has, for every shift of the
23-letter alphabet, the mirrored alphabet and backwards writing. No deciphered word has to be a known word, so misreadings are tolerated.
Real: shift 1-3 either way, mirror, reversed. The other shifts are the control. usage: python -X utf8 garbled.py file.jsonl vocab_dir out.tsv [workers]"""
import sys, os, json, time
import numpy as np
from numba import njit
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
from core import NL, OTHER, wdf
NAMES = ['shift%+d' % (k if k < 12 else k - 23) for k in range(1, 23)] + ['mirror', 'reversed']
D = np.zeros((24, 26), np.uint8)
for q, k in enumerate(range(1, 23)):
    D[q, OTHER] = OTHER
    for i in range(23): D[q, (i + k) % 23 + 1] = i + 1
D[22, OTHER] = OTHER
for i in range(23): D[22, 23 - i] = i + 1
D[23] = np.arange(26)
REAL = {'shift+1', 'shift+2', 'shift+3', 'shift-1', 'shift-2', 'shift-3', 'mirror', 'reversed'}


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
