"""Fixed-order layout fit: place reception edits by exhaustive coordinate descent.
Given an order and the received stream, each event (pos, delta, lo, hi) is moved in turn to the best position in
its range, holding the others; sweeps repeat until nothing moves. Random restarts of the free events."""
import random, sys
import numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from salib import LM, codes


def plain_index(L, order):
    W = len(order); rows, rem = divmod(L, W)
    idx = np.empty(L, dtype=np.int64); off = 0
    for c in order:
        n = rows + (c < rem)
        idx[off:off + n] = np.arange(n) * W + c
        off += n
    inv = np.empty(L, dtype=np.int64); inv[idx] = np.arange(L)
    return inv   # plain[i] = wire[inv[i]]


def build_wire(rec, L, events):
    """rec: int array of received codes; events: list of (pos, delta). Returns L codes."""
    out = []; r = 0
    evs = sorted(events)
    e = 0; n = len(rec)
    while len(out) < L:
        while e < len(evs) and evs[e][0] <= r:
            p, d = evs[e]
            if d > 0:
                out.extend([26] * d)
            else:
                r += -d
            e += 1
        if len(out) >= L:
            break
        out.append(rec[r] if r < n else 26); r += 1
    return np.array(out[:L], dtype=np.int64)


def score_codes(p):
    a = np.concatenate([[26, 26, 26], p])
    return float(LM[a[:-3], a[1:-2], a[2:-1], a[3:]].sum())


class Fit:
    def __init__(self, stream, L, order):
        self.rec = codes(stream); self.L = L; self.inv = plain_index(L, order)

    def score(self, events):
        w = build_wire(self.rec, self.L, events)
        return score_codes(w[self.inv])

    def plain(self, events):
        w = build_wire(self.rec, self.L, events)
        return ''.join('?' if x == 26 else chr(65 + x) for x in w[self.inv])


def descend(fit, ev, rng, sweeps=6, step=1):
    """ev: list of [pos, delta, mob, lo, hi]."""
    cur = fit.score([(e[0], e[1]) for e in ev])
    for _ in range(sweeps):
        moved = False
        for i in rng.sample(range(len(ev)), len(ev)):
            if ev[i][2] == 0:
                continue
            best_p, best_s = ev[i][0], cur
            for p in range(ev[i][3], ev[i][4] + 1, step):
                if p == ev[i][0]:
                    continue
                trial = [(e[0], e[1]) for e in ev]; trial[i] = (p, ev[i][1])
                s = fit.score(trial)
                if s > best_s + 1e-9:
                    best_p, best_s = p, s
            if best_p != ev[i][0]:
                ev[i][0] = best_p; cur = best_s; moved = True
        if not moved:
            break
    return cur, ev


def fit_layout(stream, L, order, events, restarts=6, seed=0):
    fit = Fit(stream, L, order)
    rng = random.Random(seed)
    best = None
    for r in range(restarts):
        ev = [list(e) for e in events]
        if r:
            for e in ev:
                if e[2] == 2:
                    e[0] = rng.randint(e[3], e[4])
        # coarse pass on free events, then fine
        s, ev = descend(fit, ev, rng, sweeps=2, step=5)
        s, ev = descend(fit, ev, rng, sweeps=8, step=1)
        if best is None or s > best[0]:
            best = (s, [tuple(e) for e in ev])
    s, ev = best
    return s / L, ev, fit.plain([(e[0], e[1]) for e in ev])
