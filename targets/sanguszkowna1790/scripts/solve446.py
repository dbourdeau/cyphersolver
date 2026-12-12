"""Simulated-annealing solver for a word-divided simple substitution (many signs -> one letter allowed).
Text = list of words, each a list of sign ids. Score = sum of 4-gram log-probs over ' w1 w2 ... ' (letters a-z + space)."""
import numpy as np, math, random, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common446 import corpus_text, CACHE
ALPHA = 'abcdefghijklmnopqrstuvwxyz '
SP = 26

def build_table(n=4):
    f = os.path.join(CACHE, 'pl4_joint.npy')
    if os.path.exists(f): return np.load(f)
    t = corpus_text()
    a = np.frombuffer(t.encode('ascii', 'ignore'), dtype=np.uint8).astype(np.int64)
    m = np.where(a == 32, SP, a - 97)
    m = m[(m >= 0) & (m <= 26)]
    idx = ((m[:-3] * 27 + m[1:-2]) * 27 + m[2:-1]) * 27 + m[3:]
    c4 = np.bincount(idx, minlength=27**4).astype(float).reshape(27**3, 27)
    # joint 4-gram log-probability (change 1, after plants failed with conditional probabilities: unseen
    # contexts scored too high and the search drifted to letters absent from the corpus)
    lp = np.log((c4 + 0.01) / c4.sum())
    lp = lp.reshape(-1)
    np.save(f, lp); return lp

class Problem:
    def __init__(self, words, nsigns):
        seq = [-1]
        for w in words: seq += list(w) + [-1]
        self.seq = np.array(seq)            # -1 = space
        self.nsigns = nsigns
        s = self.seq
        self.pos = np.arange(len(s) - 3)
    def letters(self, key):
        k = np.append(np.array(key), SP)    # index -1 -> SP
        return k[self.seq]
    def score(self, key, lp):
        L = self.letters(key)
        i = ((L[:-3] * 27 + L[1:-2]) * 27 + L[2:-1]) * 27 + L[3:]
        return lp[i].sum()

def anneal(prob, lp, rng, steps=20000, T0=8.0, T1=0.3, start=None, freq=None):
    n = prob.nsigns
    if start is None:
        # frequency-matched start: common signs to common letters, with noise
        order = list(range(26)) if freq is None else freq
        key = [order[min(int(abs(rng.gauss(0, 6))), 25)] for _ in range(n)]
    else:
        key = list(start)
    cur = prob.score(key, lp); best = (cur, list(key))
    for t in range(steps):
        T = T0 * (T1 / T0) ** (t / steps)
        k2 = list(key)
        if rng.random() < 0.6:
            k2[rng.randrange(n)] = rng.randrange(26)
        else:
            a, b = rng.randrange(n), rng.randrange(n); k2[a], k2[b] = k2[b], k2[a]
        s = prob.score(k2, lp)
        if s >= cur or rng.random() < math.exp((s - cur) / T):
            key, cur = k2, s
            if cur > best[0]: best = (cur, list(key))
    return best

def solve(words, nsigns, lp, restarts=200, steps=20000, seed=0, freq=None):
    rng = random.Random(seed); prob = Problem(words, nsigns)
    results = []
    for r in range(restarts):
        results.append(anneal(prob, lp, rng, steps=steps, freq=freq))
    results.sort(key=lambda x: -x[0])
    return results

def decode(words, key):
    return [''.join(ALPHA[key[s]] for s in w) for w in words]
