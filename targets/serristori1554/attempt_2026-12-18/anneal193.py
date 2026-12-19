"""Ciphertext-only anneal on the c. 193r-v draft transcription, simplest hypothesis: drop every 6 (read as the tall
b null), cut each line into two-figure units from its start (offset 0 or 1), homophonic substitution unit -> letter,
scored with lang/ it-cinquecento (order 4, no spaces). Control: the same run on the units shuffled.
Usage: anneal193.py offset restarts iters [shuffle]"""
import sys, random, math
import numpy as np
sys.path.insert(0, r'C:/Users/dbour/cypher')
from lang import lm

off, R, IT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
shuf = len(sys.argv) > 4
M = lm.load('it-cinquecento', order=4, spaces=False)
units = []
import os
for ln in open(os.environ.get('TX', 'transcription.txt'), encoding='utf-8'):
    if ln.startswith('#') or not ln.strip():
        continue
    k, s = ln.rstrip('\n').split('\t')[:2]
    if not k.startswith('193'):
        continue
    s = ''.join(c for c in s if c.isdigit() and c != '6')
    units += [s[i:i + 2] for i in range(off, len(s) - 1, 2)]
rng = random.Random(1)
if shuf:
    rng.shuffle(units)
types = sorted(set(units))
tix = {t: i for i, t in enumerate(types)}
U = np.array([tix[u] for u in units])
letters = 'abcdefghilmnopqrstuz'  # v folds into u in the model
L = np.array(M.encode(letters))
# Italian letter frequencies (it-cinquecento corpus is not read here; rough 16th-c. values, %), for a KL penalty
# that stops the degenerate 'iiii' optimum the n-gram model allows (18 Dec 2026 finding).
IF = dict(a=11.7,b=1.0,c=4.5,d=3.7,e=11.8,f=1.1,g=1.6,h=1.5,i=10.5,l=6.5,m=2.5,n=6.9,o=9.8,p=2.9,q=0.6,r=6.4,s=5.0,t=5.6,u=3.6,z=0.8)
PF = np.array([IF[c] for c in letters]); PF = PF / PF.sum()
LAM = 1.0
def total(key):
    x = key[U]
    q = np.bincount(x, minlength=len(letters)) / len(x) + 1e-6
    kl = float((q * np.log(q / PF)).sum())
    return M.score_idx(L[x]) - LAM * len(x) * kl
best_all = None
for r in range(R):
    key = np.array([rng.randrange(len(letters)) for _ in types])
    cur = total(key)
    best = (cur, key.copy())
    T0 = 30.0
    for it in range(IT):
        T = T0 * (1 - it / IT) + 0.5
        j = rng.randrange(len(types)); old = key[j]
        key[j] = rng.randrange(len(letters))
        s = total(key)
        if s >= cur or rng.random() < math.exp((s - cur) / T):
            cur = s
            if s > best[0]:
                best = (s, key.copy())
        else:
            key[j] = old
    print('restart', r, 'per char', round(best[0] / len(U), 3), flush=True)
    if best_all is None or best[0] > best_all[0]:
        best_all = best
s, key = best_all
txt = ''.join(letters[k] for k in key[U])
print('best per char', round(s / len(U), 3), 'units', len(U), 'types', len(types))
print(txt[:400])
