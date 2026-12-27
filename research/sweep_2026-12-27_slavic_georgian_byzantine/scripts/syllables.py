"""Catalogue 3920 (Buslaev Psalter, f. 210v; Butskikh X.23): is it a text with its syllables out of order, as X.20 and X.21 are?

Usage: python scripts/syllables.py CORPUS_DIR      (corpus as in tolerant.py)
1. Fixed routes: outside-in (the rule that reads X.21), its reverse, odd then even, and so on. 2. Free order by annealing on a 5-letter model.
Controls: real passages cut into the same number of syllables and shuffled (can the search put them back?) and syllables drawn at random.
"""
import random
import re
import sys

import numpy as np
from numba import njit, prange

import tolerant as T

sys.stdout.reconfigure(encoding="utf8")
sv = T.Solver(sys.argv[1])
SYL = "гла стра шин гло па ри зо ро хи фи ва ве де ля та ю".split()
V = "аеиоуыэюя"


def score(t):
    k = [sv.A.index(c) for c in t]
    v = 0.0
    for i in range(len(k) - 4):
        n = 0
        for a in k[i:i + 5]:
            n = n * sv.K + a
        v += sv.LP[n]
    return v / len(t)


@njit(parallel=True, cache=True)
def order(syl, ln, LP, K, rest, its, seed):
    n = len(ln)
    L = ln.sum()
    best = np.full(rest, -1e9)
    out = np.zeros((rest, n), np.int64)
    for r in prange(rest):
        np.random.seed(seed + r)
        p = np.random.permutation(n)
        buf = np.empty(L, np.int64)
        cur = -1e9
        for q in range(its):
            T_ = 6.0 * (1 - q / its) ** 1.5 + 0.1
            o = p.copy()
            i, j = np.random.randint(n), np.random.randint(n)
            if np.random.random() < 0.5:
                p[i], p[j] = p[j], p[i]
            else:
                w = np.random.randint(1, 4)
                i = np.random.randint(n - w + 1)
                blk = p[i:i + w].copy()
                rst = np.concatenate((p[:i], p[i + w:]))
                j = np.random.randint(len(rst) + 1)
                p = np.concatenate((rst[:j], blk, rst[j:]))
            m = 0
            for a in p:
                for b in range(ln[a]):
                    buf[m] = syl[a, b]
                    m += 1
            v = 0.0
            for a in range(L - 4):
                v += LP[(((buf[a] * K + buf[a + 1]) * K + buf[a + 2]) * K + buf[a + 3]) * K + buf[a + 4]]
            if v >= cur or np.random.random() < np.exp((v - cur) / T_):
                cur = v
            else:
                p = o
            if cur > best[r]:
                best[r] = cur
                out[r] = p
    return best / L, out


def run(s):
    a = np.zeros((len(s), 24), np.int64)
    for i, x in enumerate(s):
        a[i, :len(x)] = [sv.A.index(c) for c in x]
    b, p = order(a, np.array([len(x) for x in s]), sv.LP, sv.K, 48, 40000, 1)
    i = b.argmax()
    return b[i], [s[k] for k in p[i]]


n = len(SYL)
out_in = [k for i in range(n) for k in (i, n - 1 - i)][:n]
R = {"as written": list(range(n)), "outside in": out_in, "inside out": out_in[::-1], "backwards": list(range(n))[::-1],
     "odd then even": list(range(0, n, 2)) + list(range(1, n, 2)), "odd then even backwards": list(range(0, n, 2)) + list(range(1, n, 2))[::-1]}
for k in list(R):
    R["inverse of " + k] = [R[k].index(i) for i in range(n)]
for k, p in R.items():
    t = [SYL[i] for i in p]
    print("%-36s %.2f %s" % (k, score("".join(t)), "-".join(t)))
b, s = run(SYL)
print("free order: %.3f %s" % (b, "-".join(s)))
rng = random.Random(3)
pool = re.findall("[^%s]*[%s]" % (V, V), sv.held)
for z in range(6):
    i = rng.randrange(len(pool) - n)
    p = pool[i:i + n]
    q = p[:]
    rng.shuffle(q)
    b, s = run(q)
    print("real text shuffled: true %.3f found %.3f, neighbours restored %d of 15 | %s | %s" % (score("".join(p)), b, sum(x in set(zip(p, p[1:])) for x in zip(s, s[1:])), "-".join(s), "".join(p)))
r = sorted((run(rng.sample([x for x in pool if len(x) > 1], n))[0] for _ in range(20)), reverse=True)
print("random syllables, best order:", ["%.2f" % x for x in r])
