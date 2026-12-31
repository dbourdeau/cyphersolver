import ctypes
from collections import Counter
from align_c import prior, LMAX, HERE, defaultdict
B = ctypes.CDLL(str(HERE / "libbeam2.dylib"))

def search(tokens, text, starts, lex, eps=.05, wb=1.0, alpha=.5, cap=200, band=100, reverse=False, anchors=()):
    if reverse:
        n = len(text)
        P, ids, S = prior(text, starts, lex, eps, wb)
        W = LMAX + 1
        P2 = (ctypes.c_double * (n * W))(); i2 = (ctypes.c_int * (n * W))(*([-1] * (n * W)))
        for p in range(n):
            for L in range(1, min(LMAX, n - p) + 1):
                q = n - p - L
                P2[q * W + L] = P[p * W + L]; i2[q * W + L] = ids[p * W + L]
        P, ids = P2, i2; tokens = tokens[::-1]
    else:
        n = len(text); P, ids, S = prior(text, starts, lex, eps, wb)
    c = Counter(tokens); rid = {}
    rep = [rid.setdefault(t, len(rid)) if c[t] > 1 else -1 for t in tokens]
    m = len(tokens)
    anc = [-1] * (m + 1); anc[0] = 0; anc[m] = n
    for i, q in anchors:
        if reverse: i, q = m - i, n - q
        anc[i] = q
    ends = (ctypes.c_int * m)(); sc = ctypes.c_double()
    r = B.beam(m, n, LMAX, len(rid), P, ids, (ctypes.c_int * m)(*rep), ctypes.c_double(alpha), cap, band, (ctypes.c_int * (m + 1))(*anc), ends, ctypes.byref(sc))
    if r != 0:
        return None
    e = [0] + list(ends); path = [(e[i], e[i + 1]) for i in range(m)]
    if reverse:
        path = [(n - b, n - a) for a, b in path][::-1]
    return path, sc.value

