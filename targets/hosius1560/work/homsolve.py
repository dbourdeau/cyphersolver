"""Homophonic annealing on a fixed tokenisation of the Hosius figures, with a shuffled-token control.
Usage: python homsolve.py <null figure or 'none'> [restarts] [iters]
Tokenisation: points, colon, raised point and line ends split groups; 'T'+figure is one token;
the null figure (if any) is dropped; each group is cut into pairs from its start, an odd last figure is a token alone."""
import os, sys, re, random, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))
import numpy as np
from lang import lm

HERE = os.path.dirname(__file__)
M = lm.load(os.environ.get('HOSIUS_LM', 'la-letters'), order=4, spaces=False)

def tokens(null):
    lines = [l.strip() for l in open(os.path.join(HERE, '..', 'transcription.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    out = []
    for l in lines:
        for g in re.split(r'[.:\u00b7]', l):
            g = re.findall(r'T\d|\d', g)
            if null != 'none':
                g = [c for c in g if c != null]
            i = 0
            while i < len(g):
                if g[i].startswith('T'):
                    out.append(g[i]); i += 1
                elif i + 1 < len(g) and not g[i+1].startswith('T'):
                    out.append(g[i] + g[i+1]); i += 2
                else:
                    out.append(g[i]); i += 1
    return out

def anneal(seq, restarts, iters, rng):
    types = sorted(set(seq)); ti = {t: i for i, t in enumerate(types)}
    s = np.array([ti[t] for t in seq])
    A = M.A
    # letter prior from the model's unigram-ish frequencies: Latin letter frequencies
    best = (-1e9, None)
    for r in range(restarts):
        key = np.array([rng.randrange(A) for _ in types])
        cur = M.score_idx(key[s]); T0 = 4.0
        for it in range(iters):
            T = T0 * (1 - it / iters) + 0.05
            j = rng.randrange(len(types)); old = key[j]; key[j] = rng.randrange(A)
            sc = M.score_idx(key[s])
            if sc >= cur or rng.random() < math.exp((sc - cur) / T):
                cur = sc
            else:
                key[j] = old
        if cur > best[0]:
            best = (cur, key.copy())
    text = ''.join(M.alpha[k] for k in best[1][s])
    return best[0] / max(1, len(seq) - M.order + 1), text, len(types)

if __name__ == '__main__':
    null = sys.argv[1]; R = int(sys.argv[2]) if len(sys.argv) > 2 else 8; I = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    rng = random.Random(1560)
    seq = tokens(null)
    sc, text, nt = anneal(seq, R, I, rng)
    ctrl = []
    for c in range(5):
        sh = seq[:]; rng.shuffle(sh)
        ctrl.append(anneal(sh, R, I, rng)[0])
    print(f'null={null} tokens={len(seq)} types={nt} real={sc:.3f} shuffled={sorted(round(x,3) for x in ctrl)}')
    print('  ', text)
