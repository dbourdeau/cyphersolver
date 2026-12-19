"""Hidden semi-Markov EM on the c. 193 figures: hidden letters follow a fixed Italian letter-bigram model
(lang/ it-cinquecento order 2, no spaces); each letter emits a token of 1 or 2 figures; a NULL state emits one figure.
Only emissions are learned (sparse prior). The 6s are dropped (the tall b null merged with 6 in the draft).
Usage: hsmm193.py restarts iters [shuffle] [file]
Prints log-likelihood per figure and the Viterbi decode of the first lines."""
import sys, random, math
import numpy as np
sys.path.insert(0, r'C:/Users/dbour/cypher')
from lang import lm

R, IT = int(sys.argv[1]), int(sys.argv[2])
shuf = len(sys.argv) > 3 and sys.argv[3] == 'shuf'
src = sys.argv[4] if len(sys.argv) > 4 else 'transcription.txt'
M = lm.load('it-cinquecento', order=2, spaces=False)
AL = M.alpha
keep = [c for c in 'abcdefghilmnopqrstuz' if c in AL]
idx = [AL.index(c) for c in keep]
P2 = np.exp(M.lp.reshape(M.A, M.A))[np.ix_(idx, idx)]
P2 = P2 / P2.sum(1, keepdims=True)
K = len(keep)
NUL = K
S = K + 1
pn = 0.05
T = np.zeros((S, S))
T[:K, :K] = (1 - pn) * P2
T[:K, NUL] = pn
uni = np.linalg.matrix_power(P2.T, 50)[:, 0]
T[NUL, :K] = (1 - pn) * uni / uni.sum()
T[NUL, NUL] = pn
pi = np.r_[(1 - pn) * uni / uni.sum(), pn]

seqs = []
for ln in open(src, encoding='utf-8'):
    if ln.startswith('#') or not ln.strip():
        continue
    k, s = ln.rstrip('\n').split('\t')[:2]
    if not k.startswith('19'):
        continue
    s = [int(c) for c in s if c.isdigit() and c != '6']
    seqs.append(s)
if shuf:
    rnd0 = random.Random(7)
    allf = [c for s in seqs for c in s]
    rnd0.shuffle(allf)
    out, i = [], 0
    for s in seqs:
        out.append(allf[i:i + len(s)]); i += len(s)
    seqs = out
NF = sum(len(s) for s in seqs)

def tok2(a, b):
    return a * 10 + b

def run(seed):
    rng = np.random.default_rng(seed)
    E1 = rng.dirichlet(np.ones(10), S)            # one-figure emissions
    E2 = rng.dirichlet(np.ones(100) * 0.5, K)     # two-figure emissions (letters only)
    pl = np.full(K, 0.5)                          # P(len=1 | letter)
    for it in range(IT):
        c1 = np.full((S, 10), 1e-3); c2 = np.full((K, 100), 1e-3); cl = np.zeros((K, 2)) + 0.5
        LL = 0.0
        for s in seqs:
            n = len(s)
            # emission prob of a segment ending at position t (exclusive) of length d, for each state
            em = np.zeros((n + 1, 3, S))
            for t in range(1, n + 1):
                em[t, 1, :K] = pl * E1[:K, s[t - 1]]
                em[t, 1, NUL] = E1[NUL, s[t - 1]]
                if t >= 2:
                    em[t, 2, :K] = (1 - pl) * E2[:, tok2(s[t - 2], s[t - 1])]
            # forward alpha[t, j]: prob of figures[:t] with a segment of state j ending at t
            al = np.zeros((n + 1, S)); sc = np.zeros(n + 1)
            for t in range(1, n + 1):
                v = np.zeros(S)
                for d in (1, 2):
                    if t - d < 0: continue
                    prev = pi if t - d == 0 else al[t - d] @ T
                    if t - d > 0:
                        prev = prev  # al already scaled cumulatively below
                    v += prev * em[t, d]
                al[t] = v
                z = v.sum() or 1e-300
                # scaling: keep a running log and rescale both possible predecessors
                al[t] /= z; sc[t] = math.log(z)
                if t >= 2:
                    pass
            # exact scaled forward needs care with d=2 skipping a scale; recompute in log space instead
            la = np.full((n + 1, S), -np.inf)
            lT = np.log(T); lpi = np.log(pi)
            with np.errstate(divide='ignore'):
                lem = np.log(em)
            for t in range(1, n + 1):
                acc = []
                for d in (1, 2):
                    if t - d < 0: continue
                    if t - d == 0:
                        prev = lpi
                    else:
                        m = la[t - d].max()
                        prev = m + np.log(np.exp(la[t - d] - m) @ T)
                    acc.append(prev + lem[t, d])
                a = np.array(acc); m = a.max(0)
                la[t] = m + np.log(np.exp(a - m).sum(0))
            m = la[n].max(); lz = m + math.log(np.exp(la[n] - m).sum())
            LL += lz
            # backward beta[t, i]: prob of figures[t:] given a segment of state i ended at t
            lb = np.full((n + 1, S), -np.inf); lb[n] = 0.0
            for t in range(n - 1, -1, -1):
                acc = []
                for d in (1, 2):
                    if t + d > n: continue
                    acc.append(lem[t + d, d] + lb[t + d])
                a = np.array(acc); mm = a.max(0)
                nxt = mm + np.log(np.exp(a - mm).sum(0))   # over d, per next state j
                if t == 0:
                    lb[0] = 0.0; first = nxt
                else:
                    q = nxt.max(); lb[t] = q + np.log(T @ np.exp(nxt - q))
            # posteriors of segments (t-d, t, j)
            for t in range(1, n + 1):
                for d in (1, 2):
                    if t - d < 0: continue
                    if t - d == 0:
                        prev = lpi
                    else:
                        mx = la[t - d].max(); prev = mx + np.log(np.exp(la[t - d] - mx) @ T)
                    post = np.exp(prev + lem[t, d] + lb[t] - lz)
                    if d == 1:
                        c1[:, s[t - 1]] += post
                        cl[:, 0] += post[:K]
                    else:
                        c2[:, tok2(s[t - 2], s[t - 1])] += post[:K]
                        cl[:, 1] += post[:K]
        E1 = c1 / c1.sum(1, keepdims=True)
        E2 = c2 / c2.sum(1, keepdims=True)
        pl = cl[:, 0] / cl.sum(1)
        print(f'  seed {seed} it {it} LL/fig {LL / NF:.4f}', flush=True)
    return LL, E1, E2, pl

best = None
for r in range(R):
    LL, E1, E2, pl = run(r)
    if best is None or LL > best[0]:
        best = (LL, E1, E2, pl)
LL, E1, E2, pl = best
print('best LL/fig', round(LL / NF, 4), 'shuffled' if shuf else '')
for j, c in enumerate(keep):
    top2 = np.argsort(-E2[j])[:4]
    print(c, f'p1={pl[j]:.2f}', 'one:', ''.join(str(x) for x in np.argsort(-E1[j])[:3]),
          'two:', ' '.join(f'{x:02d}:{E2[j][x]:.2f}' for x in top2))
np.save('hsmm_best.npy', np.array([best[1], best[2], best[3]], dtype=object), allow_pickle=True)
