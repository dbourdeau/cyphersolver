"""Homophonic substitution with nulls, simulated annealing, Italian LM (lang/ it-cinquecento).
Usage: python solve_sa.py <runs.txt> [restarts] [crib_file]
runs.txt: one cipher run per line, tokens separated by spaces; lines starting with # ignored.
crib_file: lines 'runindex start plaintext' forcing tokens to letters (a token mapped to '_' is a null).
"""
import sys, random, math
sys.path.insert(0, 'C:/Users/dbour/cypher')
from lang import lm
import numpy as np

M = lm.load('it-cinquecento', order=4, spaces=False)
runs = [l.split() for l in open(sys.argv[1], encoding='utf-8') if l.strip() and not l.startswith('#')]
restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 20
syms = sorted({t for r in runs for t in r})
LET = list('abcdefghilmnopqrstuz') + ['_']
FREQ = dict(zip('eaiontrlscdupmvgfbhqz', [11.8, 11.7, 11.3, 9.8, 6.9, 5.6, 6.4, 6.5, 5, 4.5, 3.7, 3, 3, 2.5, 2.1, 1.6, 1.1, 0.9, 0.9, 0.5, 0.5]))
fixed = {}
if len(sys.argv) > 3:
    for l in open(sys.argv[3], encoding='utf-8'):
        if not l.strip() or l.startswith('#'):
            continue
        parts = l.split()
        if parts[0] == 'fix':
            for kv in parts[1:]:
                k, v = kv.rsplit('=', 1)
                fixed[k] = v
            continue
        if parts[0] == 'null':
            for t in parts[1:]:
                fixed[t] = '_'
            continue
        ri, st, pt = parts
        ri, st = int(ri), int(st)
        for k, ch in enumerate(pt):
            fixed[runs[ri][st + k]] = ch
NULL_PEN = 3.0
import os
GLOSS = []
if os.environ.get('GLOSS'):
    for l in open(os.environ['GLOSS'], encoding='utf-8'):
        if l.strip() and not l.startswith('#'):
            g, c = l.split('|')
            GLOSS.append((g.strip().replace(' ', ''), c.split()))
GPEN = float(os.environ.get('GPEN', '40'))
KL_W = 1.0  # per null token, in nats-ish units


def decode(key):
    return [''.join(key[t] for t in r).replace('_', '') for r in runs]


def score(key):
    s = 0.0
    n = 0
    for r in runs:
        txt = ''.join(key[t] for t in r)
        nn = txt.count('_')
        txt = txt.replace('_', '')
        if len(txt) >= 4:
            s += M.score(txt)
        n += len(txt)
        s -= NULL_PEN * nn
    # unigram KL penalty against Italian letter frequencies
    from collections import Counter
    cnt = Counter(''.join(key[t] for r in runs for t in r).replace('_', ''))
    N = sum(cnt.values()) or 1
    tot = sum(FREQ.values())
    kl = 0.0
    for ch, c in cnt.items():
        q = FREQ.get(ch, 0.3) / tot
        kl += c * math.log((c / N) / q)
    s -= KL_W * kl
    for g, c in GLOSS:
        txt = ''.join(key[t] for t in c).replace('_', '')
        if g not in txt:
            # partial credit: longest common substring length
            best = 0
            for i in range(len(g)):
                for j in range(i + best + 1, len(g) + 1):
                    if g[i:j] in txt:
                        best = j - i
                    else:
                        break
            s -= GPEN * (len(g) - best) / len(g) * 3
    return s


def anneal(seed):
    rnd = random.Random(seed)
    key = {s: fixed.get(s, rnd.choice(LET[:-1])) for s in syms}
    free = [s for s in syms if s not in fixed]
    cur = score(key)
    best, bkey = cur, dict(key)
    T0, steps = 3.0, int(__import__("os").environ.get("STEPS","40000"))
    for i in range(steps):
        T = T0 * (1 - i / steps) + 0.05
        s = rnd.choice(free)
        old = key[s]
        key[s] = rnd.choice(LET)
        if key[s] == old:
            continue
        new = score(key)
        if new >= cur or rnd.random() < math.exp((new - cur) / T):
            cur = new
            if cur > best:
                best, bkey = cur, dict(key)
        else:
            key[s] = old
    return best, bkey


if __name__ == '__main__':
    res = []
    for r in range(restarts):
        b, k = anneal(r)
        res.append((b, k))
        print(f'restart {r}: {b:.1f}  ' + ' | '.join(decode(k)), flush=True)
    res.sort(key=lambda x: -x[0])
    b, k = res[0]
    print('\nBEST', round(b, 1))
    print(' '.join(f'{s}={k[s]}' for s in syms))
    for d in decode(k):
        print(d)
