"""Joint EM: c. 193 figures unsupervised (letters under a fixed Italian bigram, 1-2 figure tokens, a NULL state) plus
410 c. 1006r force-aligned to its clear text (same emission tables; letters in order, any token length 1-2, nulls
between, word codes allowed for che/vecc/et/con/non/il/in/ascanio). b and commas removed; 6 removed.
Usage: hsmm_joint.py restarts iters c193file [rev1006] [w1006]
rev1006: the 1006r figures reversed (control). w1006: weight of the 1006r counts (default 3).
Prints LL/figure on 193, forced LL on 1006r, token table, and a Viterbi decode of the first 193 lines."""
import sys, math, re
import numpy as np
sys.path.insert(0, r'C:/Users/dbour/cypher')
from lang import lm

R, IT, F193 = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
REV = 'rev1006' in sys.argv[4:]
W1006 = float([a for a in sys.argv[4:] if re.fullmatch(r'[\d.]+', a)][0]) if any(re.fullmatch(r'[\d.]+', a) for a in sys.argv[4:]) else 3.0
M = lm.load('it-cinquecento', order=2, spaces=False)
keep = [c for c in 'abcdefghilmnopqrstuz' if c in M.alpha]
idx = [M.alpha.index(c) for c in keep]
P2 = np.exp(M.lp.reshape(M.A, M.A))[np.ix_(idx, idx)]
P2 /= P2.sum(1, keepdims=True)
K = len(keep); NUL = K; S = K + 1; pn = 0.05
T = np.zeros((S, S)); T[:K, :K] = (1 - pn) * P2; T[:K, NUL] = pn
uni = np.linalg.matrix_power(P2.T, 60)[:, 0]; uni /= uni.sum()
T[NUL, :K] = (1 - pn) * uni; T[NUL, NUL] = pn
pi = np.r_[(1 - pn) * uni, pn]
lT, lpi = np.log(T), np.log(pi)
CODES = ['che', 'vecc', 'et', 'con', 'non', 'il', 'in', 'ascanio']
NC = len(CODES)

def digits(s):
    return [int(c) for c in s if c.isdigit() and c != '6']

seqs = []
for ln in open(F193, encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    k, s = ln.rstrip('\n').split('\t')[:2]
    if k.startswith('19'): seqs.append(digits(s))
NF = sum(map(len, seqs))
GL = {'1006r L01': 'ha mandato il s ascanio che io scriva a vecc et con tutto che sabbi',
      '1006r L02': 'dato securta non mancara di romperla et servire a vecc in quel che la giudicera',
      '1006r L03': 'a suo servitio sempre che gli sia comandato'}
K1006 = []
for ln in open('tx1006_nob.txt', encoding='utf-8'):
    k, s = ln.rstrip('\n').split('\t')
    d = digits(s)
    if REV: d = d[::-1]
    words = GL[k].split()
    K1006.append((d, words))

def lse(a, axis=0):
    m = a.max(axis); return m + np.log(np.exp(a - np.expand_dims(m, axis)).sum(axis))

def emis(s, E1, E2, pl):
    n = len(s)
    with np.errstate(divide='ignore'):
        lem = np.full((n + 1, 3, S), -np.inf)
        for t in range(1, n + 1):
            lem[t, 1, :K] = np.log(pl * E1[:K, s[t - 1]]); lem[t, 1, NUL] = np.log(E1[NUL, s[t - 1]])
            if t >= 2: lem[t, 2, :K] = np.log((1 - pl) * E2[:, s[t - 2] * 10 + s[t - 1]])
    return lem

def unsup(s, E1, E2, pl, c1, c2, cl):
    n = len(s); lem = emis(s, E1, E2, pl)
    la = np.full((n + 1, S), -np.inf); pre = {}
    for t in range(1, n + 1):
        acc = []
        for d in (1, 2):
            if t - d < 0: continue
            prev = lpi if t - d == 0 else lse(la[t - d][:, None] + lT, 0)
            pre[(t, d)] = prev; acc.append(prev + lem[t, d])
        la[t] = lse(np.array(acc), 0)
    lz = lse(la[n], 0)
    lb = np.full((n + 1, S), -np.inf); lb[n] = 0
    for t in range(n - 1, 0, -1):
        nxt = lse(np.array([lem[t + d, d] + lb[t + d] for d in (1, 2) if t + d <= n]), 0)
        lb[t] = lse(lT + nxt[None, :], 1)
    for (t, d), prev in pre.items():
        post = np.exp(prev + lem[t, d] + lb[t] - lz)
        if d == 1: c1[:, s[t - 1]] += post; cl[:, 0] += post[:K]
        else: c2[:, s[t - 2] * 10 + s[t - 1]] += post[:K]; cl[:, 1] += post[:K]
    return lz

def forced(s, words, E1, E2, pl, CW, c1, c2, cl, cw, w):
    """lattice over (figure pos i, letter pos j); arcs: null(1 fig), letter(1|2 figs), word code (2 figs)."""
    letters, wst = [], {}
    for wd in words:
        wst[len(letters)] = wd; letters += [keep.index(c) if c in keep else keep.index('u') for c in wd]
    n, m = len(s), len(letters)
    with np.errstate(divide='ignore'):
        lE1, lE2, lpl, l1pl, lCW = np.log(E1), np.log(E2), np.log(pl), np.log(1 - pl), np.log(CW)
    arcs = {}
    for i in range(n + 1):
        for j in range(m + 1):
            a = []
            if i < n: a.append(('n', i + 1, j, math.log(pn) + lE1[NUL, s[i]], s[i]))
            if j < m:
                x = letters[j]
                if i < n: a.append(('1', i + 1, j + 1, math.log(1 - pn) + lpl[x] + lE1[x, s[i]], (x, s[i])))
                if i + 1 < n: a.append(('2', i + 2, j + 1, math.log(1 - pn) + l1pl[x] + lE2[x, s[i] * 10 + s[i + 1]], (x, s[i] * 10 + s[i + 1])))
                if j in wst and wst[j] in CODES and i + 1 < n:
                    ci = CODES.index(wst[j]); a.append(('w', i + 2, j + len(wst[j]), math.log(0.3) + lCW[ci, s[i] * 10 + s[i + 1]], (ci, s[i] * 10 + s[i + 1])))
            arcs[(i, j)] = a
    order = sorted(arcs, key=lambda t: (t[0] + t[1], t[0]))
    F = {(0, 0): 0.0}
    for st in order:
        if st not in F: continue
        for kind, i2, j2, lp, x in arcs[st]:
            v = F[st] + lp; k2 = (i2, j2)
            F[k2] = np.logaddexp(F[k2], v) if k2 in F else v
    lz = F.get((n, m), -np.inf)
    if not np.isfinite(lz) or c1 is None: return lz
    B = {(n, m): 0.0}
    for st in reversed(order):
        vals = [lp + B[(i2, j2)] for kind, i2, j2, lp, x in arcs[st] if (i2, j2) in B]
        if vals and st != (n, m): B[st] = lse(np.array(vals), 0)
    for st in order:
        if st not in F: continue
        for kind, i2, j2, lp, x in arcs[st]:
            if (i2, j2) not in B: continue
            p = w * math.exp(F[st] + lp + B[(i2, j2)] - lz)
            if p < 1e-6: continue
            if kind == 'n': c1[NUL, x] += p
            elif kind == '1': c1[x[0], x[1]] += p; cl[x[0], 0] += p
            elif kind == '2': c2[x[0], x[1]] += p; cl[x[0], 1] += p
            else: cw[x[0], x[1]] += p
    return lz

def run(seed):
    rng = np.random.default_rng(seed)
    E1 = rng.dirichlet(np.ones(10), S); E2 = rng.dirichlet(np.ones(100) * 0.5, K)
    pl = np.full(K, 0.5); CW = rng.dirichlet(np.ones(100), NC)
    for it in range(IT):
        c1 = np.full((S, 10), 1e-3); c2 = np.full((K, 100), 1e-3); cl = np.full((K, 2), 0.5); cw = np.full((NC, 100), 1e-2)
        LL = sum(unsup(s, E1, E2, pl, c1, c2, cl) for s in seqs)
        LF = sum(forced(d, w, E1, E2, pl, CW, c1, c2, cl, cw, W1006) for d, w in K1006)
        E1 = c1 / c1.sum(1, keepdims=True); E2 = c2 / c2.sum(1, keepdims=True)
        pl = cl[:, 0] / cl.sum(1); CW = cw / cw.sum(1, keepdims=True)
    return LL, LF, E1, E2, pl, CW

def viterbi(s, E1, E2, pl):
    n = len(s); lem = emis(s, E1, E2, pl)
    V = np.full((n + 1, S), -np.inf); bp = {}
    for t in range(1, n + 1):
        for d in (1, 2):
            if t - d < 0: continue
            if t - d == 0: prev, arg = lpi, np.full(S, -1)
            else:
                sc = V[t - d][:, None] + lT; arg = sc.argmax(0); prev = sc.max(0)
            v = prev + lem[t, d]
            upd = v > V[t]
            V[t][upd] = v[upd]
            for j in np.where(upd)[0]: bp[(t, j)] = (t - d, arg[j])
    t, j, out = n, int(V[n].argmax()), []
    while t > 0:
        out.append((j, t)); t, j = bp[(t, j)]
    return ''.join('.' if j == NUL else keep[j] for j, t in reversed(out))

best = None
for r in range(R):
    LL, LF, *rest = run(r)
    print(f'seed {r}: LL193/fig {LL / NF:.4f}  forced1006 {LF:.1f}', flush=True)
    if best is None or LL + LF > best[0] + best[1]: best = (LL, LF, *rest)
LL, LF, E1, E2, pl, CW = best
print('BEST', round(LL / NF, 4), round(LF, 1), 'rev1006' if REV else '')
for j, c in enumerate(keep):
    print(c, f'p1={pl[j]:.2f}', 'one:', ' '.join(f'{x}:{E1[j][x]:.2f}' for x in np.argsort(-E1[j])[:2]),
          'two:', ' '.join(f'{x:02d}:{E2[j][x]:.2f}' for x in np.argsort(-E2[j])[:4]))
print('NULL', ' '.join(f'{x}:{E1[NUL][x]:.2f}' for x in np.argsort(-E1[NUL])[:4]))
for ci, w in enumerate(CODES): print('code', w, ' '.join(f'{x:02d}:{CW[ci][x]:.2f}' for x in np.argsort(-CW[ci])[:2]))
for s in seqs[:4]: print(viterbi(s, E1, E2, pl))
for d, w in K1006: print(viterbi(d, E1, E2, pl))
