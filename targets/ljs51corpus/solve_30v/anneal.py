"""Blind attack on 30v.7: simulated annealing of a sign -> letter key (one letter per sign, letters may not repeat)
scored by a character n-gram model with word spaces (the dividers of the cipher are the spaces).
Run: python anneal.py [model] [restarts] [seed]     model default ar-classical-poetry"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
import numpy as np
from lang import lm
import importlib; GROUPS = importlib.import_module(os.environ.get("CHAIN", "chain")).GROUPS

MODEL = sys.argv[1] if len(sys.argv) > 1 else 'ar-classical-poetry'
RESTARTS = int(sys.argv[2]) if len(sys.argv) > 2 else 30
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
m = lm.load(MODEL)
alpha = m.alpha
LET = [c for c in alpha if c != ' ' and c != 'ة']
signs = sorted({s for g in GROUPS for s in g}, key=lambda s: int(s[1:]))
sid = {s: i for i, s in enumerate(signs)}
# token stream: -1 = space, else sign index; padded with spaces so the first and last words are scored as words
toks = [-1] * (m.order - 1)
for g in GROUPS:
    toks += [sid[s] for s in g] + [-1]
toks = np.array(toks)
sp = m.index[' ']
letidx = np.array([m.index[c] for c in LET])


def score(key):
    x = np.where(toks < 0, sp, key[np.maximum(toks, 0)])
    return m.score_idx(x)


def text(key):
    inv = {m.index[c]: c for c in alpha}
    return ' '.join(''.join(inv[key[sid[s]]] for s in g) for g in GROUPS)


def run(iters=60000, T0=6.0, T1=0.3):
    perm = letidx.copy(); np.random.shuffle(perm)
    key = perm[:len(signs)].copy(); pool = list(perm[len(signs):])
    cur = score(key); best, bk = cur, key.copy()
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        i = random.randrange(len(signs))
        if pool and random.random() < 0.5:
            j = random.randrange(len(pool)); old = key[i]; key[i] = pool[j]
            new = score(key)
            if new >= cur or random.random() < math.exp((new - cur) / T):
                pool[j] = old; cur = new
            else:
                key[i] = old
        else:
            j = random.randrange(len(signs))
            if i == j: continue
            key[i], key[j] = key[j], key[i]
            new = score(key)
            if new >= cur or random.random() < math.exp((new - cur) / T):
                cur = new
            else:
                key[i], key[j] = key[j], key[i]
        if cur > best: best, bk = cur, key.copy()
    return best, bk


np.random.seed(random.randrange(10**6))
res = []
for r in range(RESTARTS):
    b, k = run()
    res.append((b, text(k)))
    print(f'{r:3d} {b:9.2f} {text(k)}', flush=True)
print('--- best')
for b, t in sorted(res, reverse=True)[:5]:
    print(f'{b:9.2f} {t}')
