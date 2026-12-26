"""General search: every letter is written as one or two figures (any scheme, need not be a tidy prefix code).
A candidate scheme is scored by writing a large Italian sample in it and asking how well that figure stream's
4-figure statistics predict the real figure stream. No splitting of the cipher into units is needed."""
import numpy as np, numba as nb, math
from italian_model import AL, IX, K, HERE, clean
def corpus(n=120000):
    g = clean((HERE / "guicciardini.txt").read_text())[:-20000]
    step = len(g) // 6; parts = "".join(g[i*step:i*step + n // 6] for i in range(6))
    return np.array([IX[c] for c in parts], dtype=np.int64)
@nb.njit(cache=True)
def model(C, ln, d1, d2, buf):
    """encode corpus C with the code, return log P(4th figure | previous 3)"""
    n = 0
    for i in range(C.shape[0]):
        c = C[i]; buf[n] = d1[c]; n += 1
        if ln[c] == 2: buf[n] = d2[c]; n += 1
    c4 = np.zeros(10000); c3 = np.zeros(1000); c2 = np.zeros(100); c1 = np.zeros(10)
    for i in range(n - 3):
        g = ((buf[i]*10 + buf[i+1])*10 + buf[i+2]); c4[g*10 + buf[i+3]] += 1.0; c3[g] += 1.0
        c2[buf[i]*10 + buf[i+1]] += 1.0; c1[buf[i]] += 1.0
    tot = c1.sum(); out = np.empty(10000)
    for g in range(10000):
        a = g // 1000; b = (g // 100) % 10; c = (g // 10) % 10; d = g % 10
        # probability of d after (a b c), backing off to (b c), (c), then plain frequency with a small floor
        p1 = (c1[d] + 0.5) / (tot + 5.0)
        p2 = (c2[c*10 + d] + 2.0 * p1) / (c1[c] + 2.0)
        p3 = (c3[(b*10 + c)*10 + d] + 2.0 * p2) / (c2[b*10 + c] + 2.0)
        out[g] = math.log((c4[g] + 2.0 * p3) / (c3[g // 10] + 2.0))
    return out
@nb.njit(cache=True)
def sc(C, ln, d1, d2, buf, obs):
    lp = model(C, ln, d1, d2, buf); s = 0.0
    for g in range(10000):
        if obs[g] > 0: s += obs[g] * lp[g]
    return s
@nb.njit(cache=True)
def anneal(C, obs, iters, seed, T0, T1, p_single):
    np.random.seed(seed); buf = np.empty(2 * C.shape[0] + 8, dtype=np.int64)
    ln = np.ones(K, dtype=np.int64); d1 = np.random.randint(0, 10, K); d2 = np.random.randint(0, 10, K)
    for i in range(K):
        if np.random.random() > p_single: ln[i] = 2
    cur = sc(C, ln, d1, d2, buf, obs); best = cur; bl = ln.copy(); b1 = d1.copy(); b2 = d2.copy()
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        i = np.random.randint(0, K); ol, o1, o2 = ln[i], d1[i], d2[i]; j = -1
        if np.random.random() < 0.3:
            j = np.random.randint(0, K)
            if j == i: continue
            ln[i], d1[i], d2[i] = ln[j], d1[j], d2[j]; ln[j], d1[j], d2[j] = ol, o1, o2
        else:
            r = np.random.random()
            if r < 0.35: ln[i] = 1; d1[i] = np.random.randint(0, 10)
            elif r < 0.8: ln[i] = 2; d1[i] = np.random.randint(0, 10); d2[i] = np.random.randint(0, 10)
            elif ln[i] == 2: d2[i] = np.random.randint(0, 10)
            else: ln[i] = 2; d2[i] = np.random.randint(0, 10)
        s = sc(C, ln, d1, d2, buf, obs)
        if s >= cur or np.random.random() < math.exp((s - cur) / T):
            cur = s
            if cur > best: best = cur; bl = ln.copy(); b1 = d1.copy(); b2 = d2.copy()
        else:
            if j >= 0: ln[j], d1[j], d2[j] = ln[i], d1[i], d2[i]
            ln[i], d1[i], d2[i] = ol, o1, o2
    return best, bl, b1, b2
def observed(runs):
    obs = np.zeros(10000); n = 0
    for r in runs:
        a = [int(x) for x in r]
        for i in range(len(a) - 3): obs[((a[i]*10 + a[i+1])*10 + a[i+2])*10 + a[i+3]] += 1; n += 1
    return obs, n
def show(ln, d1, d2):
    return " ".join(f"{AL[i]}={d1[i]}{d2[i] if ln[i] == 2 else ''}" for i in range(K))
