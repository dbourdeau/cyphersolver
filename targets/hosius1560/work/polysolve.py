"""Polyphonic hypothesis (Elio-type papal cipher, cf. targets/alessandrino1568): each figure 1-9 stands for 2-3 letters,
0 is a null; T-signs and points dropped. The letter-to-figure assignment is annealed; for each assignment the text is
chosen by beam search with the language model. Control: the same search on shuffled figures.
Usage: python polysolve.py <model> [restarts] [iters] [controls]"""
import os, sys, re, random, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))
import numpy as np
from lang import lm

MODEL = sys.argv[1]
M = lm.load(MODEL, order=4, spaces=False)
A, K = M.A, M.order; LP = M.lp.reshape(-1, A); MOD = A ** (K - 1)
LET = [i for i, c in enumerate(M.alpha) if c not in 'kwyjv']
HERE = os.path.dirname(__file__)
lines = [l.strip() for l in open(os.path.join(HERE, '..', 'transcription.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
DIG = [int(c) for c in re.findall(r'T\d|\d', ''.join(lines)) if not c.startswith('T')]

def decode(digs, assign, beam=40, null_cost=-1.0, want_text=False):
    states = {0: (0.0, '')}
    for d in digs:
        new = {}
        for ctx, (sc, txt) in sorted(states.items(), key=lambda kv: -kv[1][0])[:beam]:
            if d == 0:
                opts = [(None, null_cost)]
            else:
                opts = [(x, 0.0) for x in assign[d]]
            for x, pen in opts:
                if x is None: nctx, ns = ctx, sc + pen; nt = txt
                else:
                    ns = sc + float(LP[ctx, x]); nctx = (ctx * A + x) % MOD
                    nt = txt + M.alpha[x] if want_text else ''
                if nctx not in new or new[nctx][0] < ns: new[nctx] = (ns, nt)
        states = new
    best = max(states.values(), key=lambda v: v[0])
    return best if want_text else best[0]

def solve(digs, R, I, rng):
    nl = sum(1 for d in digs if d)
    best = (-1e9, '')
    for r in range(R):
        owner = {x: rng.randint(1, 9) for x in LET}
        def assign_of():
            a = {d: [] for d in range(1, 10)}
            for x, d in owner.items(): a[d].append(x)
            return a
        def ok(a): return all(1 <= len(v) <= 3 for v in a.values())
        while not ok(assign_of()):
            owner = {x: rng.randint(1, 9) for x in LET}
        cur = decode(digs, assign_of())
        for it in range(I):
            T = 3.0 * (1 - it / I) + 0.05
            x = rng.choice(LET); old = owner[x]
            if rng.random() < 0.5:
                owner[x] = rng.randint(1, 9); undo = lambda: owner.__setitem__(x, old)
            else:
                y = rng.choice(LET); oy = owner[y]; owner[x], owner[y] = oy, old
                undo = lambda: (owner.__setitem__(x, old), owner.__setitem__(y, oy))
            a = assign_of()
            if not ok(a): undo(); continue
            sc = decode(digs, a)
            if sc >= cur or rng.random() < math.exp((sc - cur) / T): cur = sc
            else: undo()
        a = assign_of(); sc, txt = decode(digs, a, want_text=True)
        if sc > best[0]:
            best = (sc, txt + '   key: ' + ' '.join(f"{d}={''.join(M.alpha[x] for x in a[d])}" for d in range(1, 10)))
    return best[0] / nl, best[1]

if __name__ == '__main__':
    R = int(sys.argv[2]); I = int(sys.argv[3]); C = int(sys.argv[4])
    rng = random.Random(1560)
    sc, txt = solve(DIG, R, I, rng)
    ctrl = []
    for c in range(C):
        sh = DIG[:]; rng.shuffle(sh); ctrl.append(solve(sh, R, I, rng)[0])
    print(f'model={MODEL} real={sc:.3f} shuffled={sorted(round(x,3) for x in ctrl)}\n   {txt}', flush=True)
