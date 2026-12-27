"""Annealing under the key-structure rule of Meister's 1560s papal keys: for two-figure numbers with the same last
figure, the letter does not go down the alphabet as the first figure goes up (from a start s_u, cyclic).
Same tokenisation as homsolve.py. One-figure tokens and T-signs take any letter. Shuffled-token control.
Usage: python colsolve.py <null|none> [restarts] [iters]"""
import os, sys, random, math
sys.path.insert(0, os.path.dirname(__file__))
from homsolve import tokens, M
import numpy as np

def solve(seq, R, I, rng):
    A = M.A
    two = [t for t in set(seq) if len(t) == 2 and t.isdigit()]
    other = sorted(set(seq) - set(two))
    def letter_of(key, starts, singles, t):
        if t in singles: return singles[t]
        u = int(t[1]); pos = (int(t[0]) - starts[u]) % 10
        return key[u][pos]
    best = (-1e9, '')
    for r in range(R):
        starts = [rng.randrange(10) for _ in range(10)]
        key = [sorted(rng.randrange(A) for _ in range(10)) for _ in range(10)]
        singles = {t: rng.randrange(A) for t in other}
        def score():
            x = np.array([letter_of(key, starts, singles, t) for t in seq]); return M.score_idx(x), x
        cur, _ = score()
        for it in range(I):
            T = 4.0 * (1 - it / I) + 0.05
            mv = rng.random()
            if mv < 0.15 and other:
                t = rng.choice(other); old = singles[t]; singles[t] = rng.randrange(A)
                undo = lambda: singles.__setitem__(t, old)
            elif mv < 0.25:
                u = rng.randrange(10); old = starts[u]; starts[u] = rng.randrange(10)
                undo = lambda: starts.__setitem__(u, old)
            else:
                u = rng.randrange(10); p = rng.randrange(10); old = key[u][p]
                lo = key[u][p-1] if p > 0 else 0; hi = key[u][p+1] if p < 9 else A - 1
                key[u][p] = rng.randint(lo, hi)
                undo = lambda: key[u].__setitem__(p, old)
            sc, _ = score()
            if sc >= cur or rng.random() < math.exp((sc - cur) / T): cur = sc
            else: undo()
        sc, x = score()
        if sc > best[0]: best = (sc, ''.join(M.alpha[i] for i in x))
    return best[0] / max(1, len(seq) - M.order + 1), best[1]

if __name__ == '__main__':
    null = sys.argv[1]; R = int(sys.argv[2]) if len(sys.argv) > 2 else 6; I = int(sys.argv[3]) if len(sys.argv) > 3 else 15000
    rng = random.Random(1560); seq = tokens(null)
    sc, text = solve(seq, R, I, rng)
    ctrl = []
    for c in range(5):
        sh = seq[:]; rng.shuffle(sh); ctrl.append(solve(sh, R, I, rng)[0])
    print(f'null={null} tokens={len(seq)} real={sc:.3f} shuffled={sorted(round(x,3) for x in ctrl)}\n   {text}')
