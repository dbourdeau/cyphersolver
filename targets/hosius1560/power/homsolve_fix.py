"""SUPPLEMENTARY, not a work/ solver: homsolve.py's annealing (same tokenisation, restarts, steps, controls) with one
change to the objective: a penalty 0.5 * chi-square of the decrypt's letter counts against Latin letter frequencies,
which blocks the collapse into 'iiii'/'xxxx' strings that the order-4 models score above real Latin.
Latin frequencies: the other five passages' 400-letter windows (leave-one-out). Usage as homsolve.py, plus
env POWER_PASSAGE=P1..P6."""
import os, sys, random, math, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from homsolve import tokens, M
import gen

HERE = os.path.dirname(os.path.abspath(__file__))
me = os.environ['POWER_PASSAGE']
ref = ''.join(gen.clean(s, 400) for p, s in gen.PASSAGES.items() if p != me)
PF = np.array([(ref.count(c) + 0.5) / (len(ref) + 0.5 * M.A) for c in M.alpha])

def score(x):
    n = len(x); cnt = np.bincount(x, minlength=M.A)
    return M.score_idx(x) - 0.5 * float(((cnt - n * PF) ** 2 / (n * PF)).sum())

def anneal(seq, restarts, iters, rng):
    types = sorted(set(seq)); ti = {t: i for i, t in enumerate(types)}
    s = np.array([ti[t] for t in seq]); A = M.A
    best = (-1e9, None)
    for r in range(restarts):
        key = np.array([rng.randrange(A) for _ in types])
        cur = score(key[s]); T0 = 4.0
        for it in range(iters):
            T = T0 * (1 - it / iters) + 0.05
            j = rng.randrange(len(types)); old = key[j]; key[j] = rng.randrange(A)
            sc = score(key[s])
            if sc >= cur or rng.random() < math.exp((sc - cur) / T): cur = sc
            else: key[j] = old
        if cur > best[0]: best = (cur, key.copy())
    text = ''.join(M.alpha[k] for k in best[1][s])
    return best[0] / max(1, len(seq) - M.order + 1), text, len(types)

if __name__ == '__main__':
    null = sys.argv[1]; R = int(sys.argv[2]); I = int(sys.argv[3])
    rng = random.Random(1560); seq = tokens(null)
    sc, text, nt = anneal(seq, R, I, rng)
    ctrl = []
    for c in range(5):
        sh = seq[:]; rng.shuffle(sh); ctrl.append(anneal(sh, R, I, rng)[0])
    print(f'null={null} tokens={len(seq)} types={nt} real={sc:.3f} shuffled={sorted(round(x,3) for x in ctrl)}')
    print('  ', text)
