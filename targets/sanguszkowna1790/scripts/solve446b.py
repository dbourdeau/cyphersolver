"""Round-2 solver (PLAN_446_AMENDMENT1.md): 4-gram joint log-prob - BETA*chi2(letter counts vs corpus shares),
no letter on more than 3 signs."""
import numpy as np, math, random, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common446 import corpus_text
from solve446 import build_table, Problem, ALPHA, SP, decode
BETA = 2.0; MAXH = 3
_t = corpus_text().replace(' ', '')
SHARE = np.array([_t.count(c) for c in ALPHA[:26]], float); SHARE /= SHARE.sum()

class Problem2(Problem):
    def __init__(self, words, nsigns):
        super().__init__(words, nsigns)
        self.counts = np.bincount(self.seq[self.seq >= 0], minlength=nsigns).astype(float)
        self.N = self.counts.sum()
    def score(self, key, lp):
        base = super().score(key, lp)
        lc = np.bincount(np.array(key), weights=self.counts, minlength=26)
        exp = SHARE * self.N + 0.5
        chi = ((lc - exp) ** 2 / exp).sum()
        return base - BETA * chi

def ok(key):
    return np.bincount(np.array(key), minlength=26).max() <= MAXH

def anneal2(prob, lp, rng, steps=30000, T0=8.0, T1=0.3):
    n = prob.nsigns
    order = list(np.argsort(-SHARE))
    while True:
        key = [int(order[min(int(abs(rng.gauss(0, 7))), 25)]) for _ in range(n)]
        if ok(key): break
    cur = prob.score(key, lp); best = (cur, list(key))
    for t in range(steps):
        T = T0 * (T1 / T0) ** (t / steps)
        k2 = list(key)
        if rng.random() < 0.6:
            k2[rng.randrange(n)] = rng.randrange(26)
            if not ok(k2): continue
        else:
            a, b = rng.randrange(n), rng.randrange(n); k2[a], k2[b] = k2[b], k2[a]
        s = prob.score(k2, lp)
        if s >= cur or rng.random() < math.exp((s - cur) / T):
            key, cur = k2, s
            if cur > best[0]: best = (cur, list(key))
    return best

def solve2(words, nsigns, lp, restarts=200, steps=30000, seed=0):
    rng = random.Random(seed); prob = Problem2(words, nsigns)
    res = [anneal2(prob, lp, rng, steps=steps) for _ in range(restarts)]
    res.sort(key=lambda x: -x[0]); return res
