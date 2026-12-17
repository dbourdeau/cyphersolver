"""Homophonic-substitution annealer for the Gaddi cipher (Nov 1482 + glossed Apr 1483).
Reads transcription.txt (lines 'N1:'..'A4:'), keeps tokens, drops <clear> and {gloss}. Fixed values from fixed.tsv
(token<TAB>letter). Other tokens annealed over a-z (early norm: no j/v/k/w/y) plus '' (null) for rare tokens.
Usage: python solve.py [restarts] [iters]"""
import os, sys, re, random, math
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from lang import lm

HERE = os.path.dirname(os.path.abspath(__file__))
M = lm.load('it-cinquecento', order=5, spaces=False)


def read_lines(path=os.path.join(HERE, 'transcription.txt')):
    out = {}
    for ln in open(path, encoding='utf8'):
        m = re.match(r'^(N\d|A\d[ab]?):\s*(.*)$', ln.strip())
        if not m: continue
        body = re.sub(r'<[^>]*>', ' | ', m.group(2))
        body = re.sub(r'\{[^}]*\}', ' ', body)
        toks = [t.rstrip('?') for t in body.split()]
        out[m.group(1)] = toks
    return out


def segments(lines):
    """Split at '|' (clear text) into cipher segments."""
    segs = []
    for k, toks in lines.items():
        cur = []
        for t in toks:
            if t == '|':
                if cur: segs.append((k, cur)); cur = []
            elif t != '(not' and not t.startswith('yet') and t != 'transcribed)':
                cur.append(t)
        if cur: segs.append((k, cur))
    return segs


def load_fixed(path=os.path.join(HERE, 'fixed.tsv')):
    fx = {}
    if os.path.exists(path):
        for ln in open(path, encoding='utf8'):
            ln = ln.rstrip('\n')
            if not ln or ln.startswith('#'): continue
            a, b = ln.split('\t')[:2]
            fx[a] = b
    return fx


LET = 'abcdefghilmnopqrstuz'


def decode(segs, key):
    return [''.join(key.get(t, '?') for t in s) for _, s in segs]


def score(segs, key):
    tot = 0.0
    for _, s in segs:
        txt = ''.join(key[t] for t in s)
        if len(txt) >= 5:
            tot += M.score(txt)
    return tot


def anneal(segs, fixed, iters=60000, seed=0, T0=6.0):
    """fixed values with '|' are polyphonic: chosen per occurrence. Key maps (seg, pos) for those."""
    rnd = random.Random(seed)
    types = sorted({t for _, s in segs for t in s})
    free = [t for t in types if t not in fixed]
    poly = [(i, j) for i, (_, s) in enumerate(segs) for j, t in enumerate(s) if '|' in fixed.get(t, '')]
    key = {t: v for t, v in fixed.items() if '|' not in v}
    for t in free: key[t] = rnd.choice(LET)
    occ = {(i, j): rnd.choice(fixed[segs[i][1][j]].split('|')) for i, j in poly}

    def txt(i):
        return ''.join(occ[(i, j)] if (i, j) in occ else key[t] for j, t in enumerate(segs[i][1]))

    def sc_seg(i):
        x = txt(i)
        return M.score(x) if len(x) >= 5 else 0.0
    parts = [sc_seg(i) for i in range(len(segs))]
    cur = sum(parts); best = (cur, dict(key), dict(occ))
    where = {}
    for i, (_, s) in enumerate(segs):
        for t in set(s): where.setdefault(t, set()).add(i)
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.05
        if poly and (not free or rnd.random() < 0.35):
            o = rnd.choice(poly); old = occ[o]; occ[o] = rnd.choice(fixed[segs[o[0]][1][o[1]]].split('|'))
            aff = {o[0]}
            undo = lambda: occ.__setitem__(o, old)
        else:
            t = rnd.choice(free); old = key[t]; key[t] = rnd.choice(LET)
            aff = where[t]
            undo = lambda: key.__setitem__(t, old)
        newp = {i: sc_seg(i) for i in aff}
        new = cur + sum(newp[i] - parts[i] for i in aff)
        if new >= cur or rnd.random() < math.exp((new - cur) / T):
            cur = new
            for i in aff: parts[i] = newp[i]
            if cur > best[0]: best = (cur, dict(key), dict(occ))
        else:
            undo()
    return best


if __name__ == '__main__':
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    I = int(sys.argv[2]) if len(sys.argv) > 2 else 40000
    lines = read_lines(); segs = segments(lines); fixed = load_fixed()
    print('segments', len(segs), 'tokens', sum(len(s) for _, s in segs), 'types', len({t for _, s in segs for t in s}))
    res = [anneal(segs, fixed, I, seed=r) for r in range(R)]
    res.sort(key=lambda x: -x[0])
    for sc, key, occ in res[:2]:
        n = sum(len(s) for _, s in segs)
        print(f'score {sc:.1f} per-char {sc / n:.3f}')
        for i, (k, s) in enumerate(segs):
            print(f'  {k}: ' + ''.join(occ.get((i, j), key.get(t, '?')) for j, t in enumerate(s)))
        print('  key:', ' '.join(f'{t}={key[t]}' for t in sorted(key) if t not in fixed))
