"""Job construction for sa/salsa and result parsing."""
import os, random, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SALSA = HERE / 'sa' / 'salsa'
LMBIN = HERE / 'lm' / os.environ.get('SALAMBO_LM', 'lm_noisy.bin')


def default_events(groups, n, L, free_block=5, rng=None, big=40):
    """Events implied by the physical groups, plus free whole-group insertions for the rest of the deficit.
    groups: list of strings (concatenation = received stream); n = len(stream); L = indicator length."""
    ev = []
    pos = 0
    net = 0
    if groups:
        last_len = L % 5 or 5       # the final transmitted group is naturally short
        for gi, g in enumerate(groups):
            a, b = pos, pos + len(g)
            want = last_len if gi == len(groups) - 1 else 5
            if len(g) < want:
                ev.append((b, want - len(g), 1, a, b)); net += want - len(g)
            elif len(g) > want:
                for _ in range(len(g) - want):
                    ev.append((b - 1, -1, 1, a, b - 1)); net -= 1
            pos = b
    rest = (L - n) - net
    if rest < 0 and groups:
        # the group marks over-explain the deficit: drop the weakest (short-group) insertions first
        for i in range(len(ev) - 1, -1, -1):
            if rest >= 0:
                break
            p, d, m, lo, hi = ev[i]
            if d > 0:
                take = min(d, -rest); d -= take; rest += take
                ev[i] = (p, d, m, lo, hi)
        ev = [e for e in ev if e[1] != 0]
    if rest > big:
        # a large deficit is taken as one lost stretch (a missing sheet or a partial repeat), placed freely
        ev.append((0, rest, 2, 0, n)); rest = 0
    if rest > 0:
        while rest >= free_block:
            ev.append((0, free_block, 2, 0, n)); rest -= free_block
        if rest:
            ev.append((0, rest, 2, 0, n))
    elif rest < 0:
        for _ in range(-rest):
            ev.append((0, -1, 2, 0, n - 1))
    return ev


def job_text(W, tapes, fix=None, init=None):
    """tapes: list of (name, L, stream, events)."""
    out = [f'W {W}']
    for name, L, s, ev in tapes:
        out.append(f'TAPE {name} {L} {s}')
        for e in ev:
            out.append('EV %d %d %d %d %d' % e)
    if fix is not None:
        out.append('FIX ' + ' '.join(map(str, fix)))
    if init is not None:
        out.append('INIT ' + ' '.join(map(str, init)))
    return '\n'.join(out) + '\n'


def run(job, iters, restarts, seed, T0=12.0):
    r = subprocess.run([str(SALSA), str(LMBIN), str(iters), str(restarts), str(seed), str(T0)],
                       input=job, capture_output=True, text=True, check=True)
    return parse(r.stdout)


def parse(text):
    res = {'restarts': [], 'events': {}, 'plain': {}}
    for line in text.splitlines():
        p = line.split()
        if p[0] == 'RESTART':
            res['restarts'].append((float(p[2]), list(map(int, p[3:]))))
        elif p[0] == 'BEST':
            res['score'] = float(p[1]); res['W'] = int(p[3]); res['order'] = list(map(int, p[5:]))
        elif p[0] == 'EVENTS':
            res['events'][p[1]] = [tuple(map(int, x.split(':'))) for x in p[2:]]
        elif p[0] == 'PLAIN':
            res['plain'][p[1]] = p[2] if len(p) > 2 else ''
    return res


def ranks_from_order(order):
    r = [0] * len(order)
    for k, c in enumerate(order):
        r[c] = k
    return r


def order_from_ranks(ranks):
    return sorted(range(len(ranks)), key=lambda c: ranks[c])
