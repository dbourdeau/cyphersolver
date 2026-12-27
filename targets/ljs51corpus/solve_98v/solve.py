"""98v.10: independent re-run of the ciphertext-only search, with controls.
One letter per sign, one sign per letter (17 signs into 28 letters), dividers = spaces.
Score = char 5-gram (ar-classical-poetry) for the search; the pool is re-ranked with a word model (unigram with a char-model back-off).
  python solve.py real   [restarts]      the cipher
  python solve.py verse  [n] [restarts]  positive control: n real verses with 48-55 letters, 11-13 words, 15-19 different letters
  python solve.py shuf   [n] [restarts]  negative control: the signs shuffled inside the group frame, the pattern of groups 4, 7, 12 kept
Run from the repository root with PYTHONUTF8=1."""
import sys, os, math, random, collections, pickle, json
sys.path[:0] = [os.getcwd(), 'targets/ljs51corpus/solve_30v']
import numpy as np
from numba import njit
from lang import lm
from chain98 import GROUPS
m = lm.load('ar-classical-poetry'); A = m.A; LP = np.asarray(m.lp, dtype=np.float32); ALPHA = m.alpha
SP = m.index[' ']; LET = np.array([m.index[c] for c in ALPHA if c != ' '])

@njit(cache=True)
def sc(lp, A, toks, key, sp):
    n = len(toks); t = 0.0; M = A**4; ctx = 0
    for i in range(n):
        c = sp if toks[i] < 0 else key[toks[i]]
        full = ctx * A + c
        if i >= 4: t += lp[full]
        ctx = full % M
    return t

@njit(cache=True)
def anneal(lp, A, toks, ns, let, sp, iters, T0, T1, seed):
    np.random.seed(seed)
    p = let.copy(); np.random.shuffle(p); n = len(p)
    cur = sc(lp, A, toks, p, sp); best = cur; bk = p.copy()
    for it in range(iters):
        T = T0 * (T1 / T0) ** (it / iters)
        i = np.random.randint(ns); j = np.random.randint(n)
        if i == j: continue
        p[i], p[j] = p[j], p[i]
        new = sc(lp, A, toks, p, sp)
        if new >= cur or np.random.random() < math.exp((new - cur) / T):
            cur = new
            if cur > best: best = cur; bk = p.copy()
        else: p[i], p[j] = p[j], p[i]
    return best, bk

def prep(groups):
    ids = {}; toks = [-1] * 4
    for g in groups: toks += [ids.setdefault(s, len(ids)) for s in g] + [-1]
    return np.array(toks), ids

def uni():
    f = 'lang/cache/ar98_uni.pkl'
    if not os.path.exists(f):
        c = collections.Counter(lm.norm(open('lang/corpora/ar-classical-poetry.txt', encoding='utf8').read(), 'arabic28').split())
        pickle.dump(c, open(f, 'wb'))
    return pickle.load(open(f, 'rb'))
U = uni(); N = sum(U.values())
def wscore(words):
    t = 0
    for w in words:
        x = m.score('    ' + w + ' ') - 4.0                     # out-of-list word: spelled by the char model, with a penalty
        t += max(x, math.log(U[w] / N)) if U[w] else x
    return t

def solve(groups, restarts, seed=0, iters=60000):
    toks, ids = prep(groups); pool = {}
    for r in range(restarts):
        b, k = anneal(LP, A, toks, len(ids), LET, SP, iters, 6.0, 0.35, seed * 100003 + r)
        ws = [''.join(ALPHA[k[ids[s]]] for s in g) for g in groups]
        pool[' '.join(ws)] = b
    out = [(b, wscore(t.split()), t) for t, b in pool.items()]
    return out, toks, ids

def verses(n, seed=98):
    v = []
    for l in open('lang/corpora/ar-classical-poetry.txt', encoding='utf8'):
        w = lm.norm(l, 'arabic28').split(); s = ''.join(w)
        if 48 <= len(s) <= 55 and 11 <= len(w) <= 13 and 15 <= len(set(s)) <= 19: v.append(w)
    random.Random(seed).shuffle(v); return v[:n]

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'real':
        out, *_ = solve(GROUPS, int(sys.argv[2]))
        print('by char 5-gram'); [print(f'{b:8.2f} {w:8.2f} {t}') for b, w, t in sorted(out, reverse=True)[:12]]
        print('by word model'); [print(f'{b:8.2f} {w:8.2f} {t}') for b, w, t in sorted(out, key=lambda x: -x[1])[:12]]
        print('by sum'); [print(f'{b+w:8.2f} {t}') for b, w, t in sorted(out, key=lambda x: -x[0]-x[1])[:12]]
    elif mode == 'verse':
        ok = {'char': 0, 'word': 0, 'sum': 0}; n = int(sys.argv[2])
        for i, w in enumerate(verses(n)):
            out, *_ = solve([list(x) for x in w], int(sys.argv[3]), seed=i + 1); true = ' '.join(w); L = [c for c in true if c != ' ']
            line = []
            for name, f in [('char', lambda x: x[0]), ('word', lambda x: x[1]), ('sum', lambda x: x[0] + x[1])]:
                t = max(out, key=f)[2]; acc = sum(a == b for a, b in zip([c for c in t if c != ' '], L)) / len(L)
                ok[name] += acc >= .9; line.append(f'{name} {acc:.2f}')
            tb = m.score('    ' + true + ' '); print(i, *line, f'true {tb:.1f}/{wscore(w):.1f} best {max(out)[0]:.1f}', true, flush=True)
        print('>=90% right:', ok, 'of', n)
    elif mode == 'shuf':
        n = int(sys.argv[2]); B = []; W = []; S = []
        free = [(i, j) for i, g in enumerate(GROUPS) for j in range(len(g)) if i not in (3, 6, 11)]
        for i in range(n):
            rr = random.Random(9800 + i); v = [GROUPS[a][b] for a, b in free]; rr.shuffle(v)
            G = [list(g) for g in GROUPS]
            for (a, b), s in zip(free, v): G[a][b] = s
            out, *_ = solve(G, int(sys.argv[3]), seed=1000 + i)
            B.append(max(o[0] for o in out)); W.append(max(o[1] for o in out)); S.append(max(o[0] + o[1] for o in out))
            t = max(out, key=lambda o: o[0] + o[1]); print(i, f'{B[-1]:.1f} {W[-1]:.1f} {S[-1]:.1f}', t[2], flush=True)
        for nme, x in [('char', B), ('word', W), ('sum', S)]:
            x = np.array(x); print(nme, f'mean {x.mean():.1f} sd {x.std():.1f} max {x.max():.1f}')
