"""Flexible tokenisation, after the Delfino key (Meister IV 16): a figure may stand alone as a vowel (a e i o u) or as
the null, or begin a two-figure number. Two-figure numbers follow the alphabetical-column rule (see colsolve.py).
T-signs are treated as word signs and emit nothing. For each key the best split is found by beam search with the
language model; the key is annealed. Shuffled-figure control (figures shuffled within the whole text, groups kept).
Usage: python flexsolve.py <null|none> [restarts] [iters] [controls]"""
import os, sys, random, math, re
sys.path.insert(0, os.path.dirname(__file__))
from homsolve import M, HERE
import numpy as np

A = M.A; K = M.order; LP = M.lp
VOW = [M.alpha.index(c) for c in 'aeiou']
NONE, NULL = -1, -2

def groups():
    lines = [l.strip() for l in open(os.path.join(HERE, '..', 'transcription.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    out = []
    for l in lines:
        for g in re.split(r'[.:\u00b7]', l):
            g = [c for c in re.findall(r'T\d|\d', g) if not c.startswith('T')]
            if g: out.append(g)
    return out

def decode(G, key, starts, single, beam=12):
    beams = [((), 0.0)]               # (last K-1 letters, score)
    out_best = None
    for g in G:
        # within a group: positions; state = (pos, ctx) ; do beam over positions
        layer = {0: beams}
        n = len(g)
        for i in range(n):
            if i not in layer: continue
            cur = sorted(layer.pop(i), key=lambda b: -b[1])[:beam]
            d = int(g[i])
            opts = []
            s = single[d]
            if s == NULL: opts.append((1, None))
            elif s != NONE: opts.append((1, s))
            if i + 1 < n:
                u = int(g[i+1]); opts.append((2, key[u][(d - starts[u]) % 10]))
            if not opts: opts.append((1, None))      # forced: an unparsable lone figure emits nothing, with a cost
            for ln, let in opts:
                pen = -3.0 if (ln == 1 and let is None and s != NULL) else 0.0
                for ctx, sc in cur:
                    if let is None: nb = (ctx, sc + pen)
                    else:
                        add = 0.0
                        if len(ctx) == K - 1:
                            idx = 0
                            for c in ctx: idx = idx * A + c
                            add = LP[idx * A + let]
                        nb = ((ctx + (let,))[-(K-1):], sc + add)
                    layer.setdefault(i + ln, []).append(nb)
        beams = sorted(layer.get(n, []), key=lambda b: -b[1])[:beam]
    return beams[0][1]

def decode_text(G, key, starts, single):
    # greedy reconstruction for display: re-run beam keeping strings
    beams = [('', 0.0)]
    for g in G:
        layer = {0: beams}; n = len(g)
        for i in range(n):
            if i not in layer: continue
            cur = sorted(layer.pop(i), key=lambda b: -b[1])[:12]; d = int(g[i]); s = single[d]; opts = []
            if s == NULL: opts.append((1, None))
            elif s != NONE: opts.append((1, s))
            if i + 1 < n: u = int(g[i+1]); opts.append((2, key[u][(d - starts[u]) % 10]))
            if not opts: opts.append((1, None))
            for ln, let in opts:
                for txt, sc in cur:
                    if let is None: layer.setdefault(i+ln, []).append((txt + ('' if s == NULL else '?'), sc - (0 if s == NULL else 3)))
                    else:
                        t2 = txt + M.alpha[let]; add = 0.0
                        tl = re.sub('[^a-z]', '', t2)
                        if len(tl) >= K:
                            idx = 0
                            for c in tl[-K:]: idx = idx * A + M.alpha.index(c)
                            add = LP[idx]
                        layer.setdefault(i+ln, []).append((t2, sc + add))
        beams = sorted(layer.get(n, []), key=lambda b: -b[1])[:12]
        beams = [(b[0] + '|', b[1]) for b in beams]
    return beams[0][0]

def solve(G, null, R, I, rng):
    nlet = sum(len(g) for g in G) / 1.6
    best = (-1e9, None)
    for r in range(R):
        starts = [rng.randrange(10) for _ in range(10)]
        key = [sorted(rng.randrange(A) for _ in range(10)) for _ in range(10)]
        single = [NONE] * 10
        if null != 'none': single[int(null)] = NULL
        for d in range(10):
            if single[d] != NULL and rng.random() < 0.3: single[d] = rng.choice(VOW)
        cur = decode(G, key, starts, single)
        for it in range(I):
            T = 3.0 * (1 - it / I) + 0.05; mv = rng.random()
            if mv < 0.12:
                d = rng.randrange(10)
                if single[d] == NULL: continue
                old = single[d]; single[d] = rng.choice(VOW + [NONE, NONE])
                undo = lambda: single.__setitem__(d, old)
            elif mv < 0.22:
                u = rng.randrange(10); old = starts[u]; starts[u] = rng.randrange(10)
                undo = lambda: starts.__setitem__(u, old)
            else:
                u = rng.randrange(10); p = rng.randrange(10); old = key[u][p]
                lo = key[u][p-1] if p > 0 else 0; hi = key[u][p+1] if p < 9 else A - 1
                key[u][p] = rng.randint(lo, hi); undo = lambda: key[u].__setitem__(p, old)
            sc = decode(G, key, starts, single)
            if sc >= cur or rng.random() < math.exp((sc - cur) / T): cur = sc
            else: undo()
        if cur > best[0]: best = (cur, decode_text(G, key, starts, single))
    return best[0] / nlet, best[1]

if __name__ == '__main__':
    null = sys.argv[1]; R = int(sys.argv[2]); I = int(sys.argv[3]); C = int(sys.argv[4])
    rng = random.Random(1560); G = groups()
    sc, text = solve(G, null, R, I, rng)
    ctrl = []
    flat = [c for g in G for c in g]
    for c in range(C):
        sh = flat[:]; rng.shuffle(sh); it = iter(sh); Gs = [[next(it) for _ in g] for g in G]
        ctrl.append(solve(Gs, null, R, I, rng)[0])
    print(f'null={null} real={sc:.3f} shuffled={sorted(round(x,3) for x in ctrl)}\n   {text}', flush=True)
