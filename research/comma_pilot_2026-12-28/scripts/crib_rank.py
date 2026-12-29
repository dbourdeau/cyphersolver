"""Re-rank crib.py rows: gain of the letter model over the unknown stretches of the line when deciphered, against the best wrong key.
usage: python -X utf8 crib_rank.py rows.tsv vocab_dir out.tsv"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
from crib import rare, GAP
A = core.A
VK = os.environ.get('VKEY', 'bfkpx')  # same key as crib.py was run with
WRONG = ['cglqr' if VK != 'cglqy' else 'zndts', 'dghqz', 'mszgl', 'rcsgm', 'gmqyz', 'hgpzl']


def dmap(v):
    m = np.arange(27, dtype=np.uint8)
    for a, c in zip('aeiou', v): m[core.IX[c]] = core.IX[a]
    return m


D = [dmap(v) for v in [VK] + WRONG]
rf, vd, of = sys.argv[1:4]
df = np.load(os.path.join(vd, 'df.npy'), mmap_mode='r'); lp = np.load(os.path.join(vd, 'lp.npy')).reshape(25, 25, 25)
R = []
for l in open(rf, encoding='utf8'):
    c = l.rstrip('\n').split('\t'); x = rare(core.enc(c[-1]), df, 5)
    # unknown words only, single spaces
    W = [w for w in ''.join('|' if v == GAP else ' ' if v in (0, 25) else '*' if v == 24 else A[v - 1] for v in x).replace('|', ' ').split() if len(w) >= 3]
    best = []
    for d in D:
        t = []
        for w in W:
            a = [0, 0] + [core.IX.get(ch, 24) for ch in w] + [0]; b = [int(d[v]) for v in a]
            ch = sum(p != q for p, q in zip(a, b))
            if ch < 2: continue
            g = sum(lp[b[i - 2], b[i - 1], b[i]] - lp[a[i - 2], a[i - 1], a[i]] for i in range(2, len(a)) if 24 not in (a[i], a[i - 1], a[i - 2]))
            t.append(float(g))
        best.append(sum(v for v in t if v > 0) + 0.5 * sum(v for v in t if v < 0))
    R.append((round(best[0] - max(0, max(best[1:])) * 0.5, 1), round(best[0], 1), *c))
R.sort(key=lambda r: -r[0])
with open(of, 'w', encoding='utf8') as f:
    for r in R: f.write('\t'.join(map(str, r)) + '\n')
