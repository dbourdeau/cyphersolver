#!/usr/bin/env python3
"""Two checks of key.tsv.
  python check.py CORPUS             is the key better than the same values dealt out at random among the signs?
  python check.py blind FILE         share of the letter signs on which blind solver runs (solver.c output) agree with key.tsv
CORPUS is plain a-z text, one book per line (22 letters: j=i, v=w=u, k=c)."""
import math, random, re, sys
from collections import Counter
from decode import R, K, H
KIND = {l.split('\t')[0]: l.split('\t')[2] for l in open(H/'key.tsv', encoding='utf-8')}
LET = [s for s in K if KIND[s] == 'letter']
if sys.argv[1] == 'blind':
    use = Counter(s for r in R for s in r if s in LET); n = sum(use.values())
    for l in open(sys.argv[2], encoding='utf-8'):
        g = dict(re.findall(r'(\S+)=(\S+)', l))
        if len(g) > 30: print(f'{100*sum(c for s, c in use.items() if g.get(s) == K[s])/n:.1f}% of {n}')
    sys.exit()
t = open(sys.argv[1]).read(30_000_000); C = Counter(); D = Counter()
for i in range(len(t)-3):
    g = t[i:i+4]
    if '\n' not in g: C[g] += 1; D[g[:3]] += 1
def score(k):
    z = n = 0
    for r in R:
        for s in ''.join(k[x] if x in k and x in LETS else '|' for x in r if x != ':.').split('|'):
            for i in range(len(s)-3): z += math.log((C[s[i:i+4]]+.3)/(D[s[i:i+3]]+6.6)); n += 1
    return z/n
LETS = set(LET); v = [K[s] for s in LET]; o = score(K); random.seed(1); rs = []
for _ in range(2000):
    random.shuffle(v); rs.append(score(dict(zip(LET, v))))
m = sum(rs)/len(rs); sd = (sum((x-m)**2 for x in rs)/len(rs))**.5
print(f'key {o:.3f} per letter; shuffled mean {m:.3f}, sd {sd:.3f}, best of 2000 {max(rs):.3f}; z = {(o-m)/sd:.1f}')
