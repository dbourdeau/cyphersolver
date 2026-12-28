"""Count, for each candidate, the places of the passing letters where the joint alignment (key.tsv + candidates) puts it on its word.
support.py key.tsv cand.txt outtable name=cipher,clear ..."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concordance import *
W = 60; AFF = {'ge', 'be', 'ont', 'kon', 'zig', 'lijk'}
OPEN = {'1690', 'b585', 'b587', 'v636', 'v637'}
key = load_key(sys.argv[1]); cand = {g: v for g, v in load_key(sys.argv[2]).items() if g not in OPEN and g not in key}
use = {g: v for g, v in key.items() if not (g[0] == 's' and v in AFF)}; use.update(cand)
vals = {g: variants(v) for g, v in use.items()}
sup = {g: {} for g in cand}
for a in sys.argv[4:]:
    name, f = a.split('='); cp, tp = f.split(','); ci = load_cipher(cp); words = load_clear(tp); n = len(words)
    T = [(i, g.rstrip('-')) for i, g in enumerate(ci) if '?' not in g and g.rstrip('-') in use]
    tab = [[0] * (n + 1)]; bk = []
    for r, g in T:
        c = r / len(ci) * n; lo, hi = max(0, int(c - W)), min(n, int(c + W) + 1); prev = tab[-1]; cur = prev[:]; b = [None] * (n + 1)
        for j in range(lo, hi):
            for v in vals[g]:
                if j + len(v) <= n and all(eq(x, y) for x, y in zip(v, words[j:j + len(v)])) and prev[j] + 1 > cur[j + len(v)]:
                    cur[j + len(v)] = prev[j] + 1; b[j + len(v)] = j
        for j in range(1, n + 1):
            if cur[j - 1] > cur[j]: cur[j] = cur[j - 1]; b[j] = -1
        tab.append(cur); bk.append(b)
    j = n; hit = set()
    for k in range(len(T) - 1, -1, -1):
        while bk[k][j] == -1: j -= 1
        if bk[k][j] is not None: hit.add(k); j = bk[k][j]
    print(name, 'joint', len(hit), 'of', len(T))
    for k, (i, g) in enumerate(T):
        if g in cand:
            s = sup[g].setdefault(name, [0, 0]); s[1] += 1; s[0] += k in hit
out = ['group\tvalue\tplaces']
for g, v in cand.items():
    out.append(f"{g}\t{v}\t" + ' '.join(f"{n}:{a}/{b}" for n, (a, b) in sup[g].items()))
    if sum(a for a, b in sup[g].values()) < sum(b for a, b in sup[g].values()): print('PARTLY', out[-1])
open(sys.argv[3], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(cand), 'values')
