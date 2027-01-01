"""wsolve.py : solver for a code of whole words: simulated annealing of the table  cover word -> plain word.

One update scores the whole plaintext vocabulary for one cover word at once
(rows of a precomputed matrix for the neighbours + sparse trigram corrections), then samples from it.
"""
import os, json, math, tempfile
import numpy as np
from numba import njit
CORPUS = os.environ.get('CORPUS_DIR') or os.path.join(tempfile.gettempdir(), 'villena1516_corpus')
LM = os.path.join(CORPUS, 'lm')

class Model:
    def __init__(s, d=LM):
        m = lambda n: np.load(f'{d}/{n}.npy', mmap_mode='r')
        s.R, s.C, s.LP, s.BO, s.P1 = m('R'), m('C'), m('LP'), m('BO'), np.load(f'{d}/P1.npy')
        s.T = [(m(f'{t}_ptr'), m(f'{t}_col'), m(f'{t}_val')) for t in ('T1', 'T2', 'T3')]
        s.vocab = json.load(open(f'{d}/vocab.json', encoding='utf-8')); s.V = len(s.vocab); s.idx = {w: i for i, w in enumerate(s.vocab)}

@njit(cache=True, fastmath=True)
def _tri(a, b, c, V, LP, BO, p1, c1, v1):
    r = BO[a, b] + LP[b, c]
    k = a * V + b; lo, hi = p1[k], p1[k + 1]
    while lo < hi:
        m = (lo + hi) >> 1
        if c1[m] < c: lo = m + 1
        else: hi = m
    if lo < p1[k + 1] and c1[lo] == c: r += v1[lo]
    return r

@njit(cache=True, fastmath=True)
def total(p, V, LP, BO, p1, c1, v1):
    s = 0.0
    for i in range(2, len(p)): s += _tri(p[i-2], p[i-1], p[i], V, LP, BO, p1, c1, v1)
    return s

@njit(cache=True, fastmath=True)
def score_all(t, p, occ_ptr, occ, V, R, C, p1, c1, v1, p2, c2, v2, p3, c3, v3, out):
    out[:] = 0.0
    for q in range(occ_ptr[t], occ_ptr[t + 1]):
        i = occ[q]; a, b, d, e = p[i-2], p[i-1], p[i+1], p[i+2]
        rb = R[b]; cd = C[d]
        for w in range(V): out[w] += rb[w] + cd[w]
        k = a * V + b
        for j in range(p1[k], p1[k + 1]): out[c1[j]] += v1[j]
        k = b * V + d
        for j in range(p2[k], p2[k + 1]): out[c2[j]] += v2[j]
        k = d * V + e
        for j in range(p3[k], p3[k + 1]): out[c3[j]] += v3[j]

@njit(cache=True, fastmath=True)
def anneal(seed, seq, K, free, occ_ptr, occ, f, V, LP, BO, R, C, p1, c1, v1, p2, c2, v2, p3, c3, v3,
           T0, T1, sweeps, lam, base, xlx, idw, idb):
    """base[w] = tokens already tied to w by fixed types; xlx[n] = n log n.
    Channel term: sum_w [ sum_{c->w} n_c log n_c - N_w log N_w ], i.e. log P(cover word | plain word)."""
    np.random.seed(seed); n = len(seq); p = np.empty(n, np.int64)
    for i in range(n): p[i] = f[seq[i]]
    used = np.zeros(V, np.int64); NW = base.copy()
    for k in range(K):
        if free[k]: used[f[k]] += 1; NW[f[k]] += occ_ptr[k + 1] - occ_ptr[k]
    order = np.array([k for k in range(K) if free[k]]); s = np.empty(V, np.float32); w8 = np.empty(V, np.float64)
    best = -1e30; bf = f.copy()
    for sw in range(sweeps):
        T = T0 * (T1 / T0) ** (sw / max(1, sweeps - 1))
        np.random.shuffle(order)
        for t in order:
            nocc = occ_ptr[t + 1] - occ_ptr[t]
            score_all(t, p, occ_ptr, occ, V, R, C, p1, c1, v1, p2, c2, v2, p3, c3, v3, s)
            used[f[t]] -= 1; NW[f[t]] -= nocc
            if idw[t] >= 0: s[idw[t]] += idb[t]
            if nocc >= 4: s[0] = -1e9; s[1] = -1e9; s[2] = -1e9      # no wildcard for a frequent sign
            m = -1e30
            for w in range(V):
                if NW[w] > 0: s[w] += xlx[nocc] - xlx[NW[w] + nocc] + xlx[NW[w]]
                if used[w] > 0: s[w] -= lam
                if s[w] > m: m = s[w]
            z = 0.0
            for w in range(V):
                x = (s[w] - m) / T
                if x > -30.0: z += math.exp(x)
                w8[w] = z
            r = np.random.random() * z; lo, hi = 0, V - 1
            while lo < hi:
                mid = (lo + hi) >> 1
                if w8[mid] < r: lo = mid + 1
                else: hi = mid
            f[t] = lo; used[lo] += 1; NW[lo] += nocc
            for q in range(occ_ptr[t], occ_ptr[t + 1]): p[occ[q]] = lo
        if sw > sweeps * 0.6:
            sc = total(p, V, LP, BO, p1, c1, v1)
            for w in range(V):
                if NW[w] > 0: sc -= xlx[NW[w]]
                if used[w] > 1: sc -= lam * (used[w] - 1)
            for k in range(K):
                if free[k]:
                    sc += xlx[occ_ptr[k + 1] - occ_ptr[k]]
                    if idw[k] == f[k]: sc += idb[k]
            if sc > best: best = sc; bf = f.copy()
    return best, bf

class Problem:
    """tokens: list of strings; '<SYM>' reads as a name, '|' as a break, types rarer than minf stay <unk>."""
    def __init__(s, tokens, M, minf=3, fixed=None, clear=None):
        "clear: {type: (plain key, bonus)} for forms that may stand for themselves"
        import collections
        s.M = M; s.tokens = tokens; s.cnt = collections.Counter(tokens)
        s.types = sorted(s.cnt, key=lambda t: (-s.cnt[t], t)); s.K = len(s.types); s.tid = {t: i for i, t in enumerate(s.types)}
        pad = [s.K, s.K]; s.seq = np.array(pad + [s.tid[t] for t in tokens] + pad, dtype=np.int64)
        fixed = dict(fixed or {}); fixed.setdefault('<SYM>', '<name>'); fixed.setdefault('|', '<unk>'); fixed.setdefault('<num>', '<num>')
        s.free = np.zeros(s.K + 1, dtype=np.bool_); s.f0 = np.zeros(s.K + 1, dtype=np.int64)
        for t, i in s.tid.items():
            if t in fixed: s.f0[i] = M.idx[fixed[t]]
            elif s.cnt[t] >= minf: s.free[i] = True
        s.base = np.zeros(M.V, dtype=np.int64); s.idw = np.full(s.K + 1, -1, dtype=np.int64); s.idb = np.zeros(s.K + 1)
        for t, (w, b) in (clear or {}).items():
            if t in s.tid and w in M.idx: s.idw[s.tid[t]] = M.idx[w]; s.idb[s.tid[t]] = b
        for t, i in s.tid.items():
            if not s.free[i]: s.base[s.f0[i]] += s.cnt[t]
        s.xlx = np.array([0.0] + [x * math.log(x) for x in range(1, len(tokens) + 5)])
        o = [[] for _ in range(s.K + 1)]
        for i, t in enumerate(s.seq):
            if 2 <= i < len(s.seq) - 2: o[t].append(i)
        s.occ_ptr = np.cumsum([0] + [len(x) for x in o]).astype(np.int64); s.occ = np.array([y for x in o for y in x], dtype=np.int64)
    def channel(s, f, lam):
        N = {}; u = {}
        for i in range(s.K):
            c = int(s.occ_ptr[i + 1] - s.occ_ptr[i])
            if s.free[i]: N[f[i]] = N.get(f[i], 0) + c; u[f[i]] = u.get(f[i], 0) + 1
        r = sum(c * math.log(c) for i in range(s.K) if s.free[i] for c in [int(s.occ_ptr[i + 1] - s.occ_ptr[i])])
        for w in set(N) | set(np.nonzero(s.base)[0]):
            t = N.get(w, 0) + int(s.base[w]); r -= t * math.log(t) if t else 0
        return r - lam * sum(x - 1 for x in u.values()) + sum(s.idb[i] for i in range(s.K) if s.free[i] and s.idw[i] == f[i])
    def solve(s, seed, T0=60., T1=1.0, sweeps=250, lam=4., start=None):
        M = s.M; f = s.f0.copy(); rng = np.random.default_rng(seed)
        for i in range(s.K):
            if s.free[i]: f[i] = rng.integers(3, 400) if start is None or s.cnt[s.types[i]] >= 4 else (s.idw[i] if s.idw[i] >= 0 else 0)
        if start is not None:
            for t, w in start.items():
                if t in s.tid and s.free[s.tid[t]]: f[s.tid[t]] = M.idx.get(w, 0)
        (p1, c1, v1), (p2, c2, v2), (p3, c3, v3) = M.T
        sc, bf = anneal(seed, s.seq, s.K, s.free, s.occ_ptr, s.occ, f, M.V, M.LP, M.BO, M.R, M.C, p1, c1, v1, p2, c2, v2, p3, c3, v3,
                        T0, T1, sweeps, lam, s.base, s.xlx, s.idw, s.idb)
        return sc, {s.types[i]: M.vocab[bf[i]] for i in range(s.K) if s.free[i]}
    def score(s, table, lam=4.):
        M = s.M; f = s.f0.copy()
        for t, w in table.items():
            if t in s.tid: f[s.tid[t]] = M.idx.get(w, 0)
        p1, c1, v1 = M.T[0]; return total(f[s.seq], M.V, M.LP, M.BO, p1, c1, v1) + s.channel(f, lam)
