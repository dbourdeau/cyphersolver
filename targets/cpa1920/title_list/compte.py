#!/usr/bin/env python3
"""Appariement automatique ligne <-> titre (PROTOCOLE.md). Usage: compte.py key_new.tsv liste.tsv"""
import sys,re,random,unicodedata,collections
def norm(s): return re.sub('[^A-Z0-9]','',unicodedata.normalize('NFKD',s.upper()))
K=collections.defaultdict(dict)
for l in open(sys.argv[1],encoding='utf-8'):
    p=l.rstrip('\n').split('\t'); m=re.match(r'^(\d+)/(\d+)$',p[0])
    if m: K[int(m[1])][int(m[2])]=p[1]
L=[norm(''.join(l.rstrip('\n').split('\t'))) for l in open(sys.argv[2],encoding='utf-8')]
def fits(cells,t): return all(c-3<len(t) and t[c-3] in v.split('|') for c,v in cells.items())
def assign(K):
    out={}
    for r,cells in K.items():
        c={c:v for c,v in cells.items() if c>=3}
        if len(c)<3: continue
        m=[i for i,t in enumerate(L) if fits(c,t)]
        if len(m)==1: out[r]=(m[0],len(c))
        elif m: out[r]=(None,len(c))
    return out
a=assign(K)
for r in sorted(K):
    n=sum(c>=3 for c in K[r])
    i=a.get(r,(None,0))[0]
    if i is not None: print(f'ligne {r:2d} : entree {i+1:2d} {L[i]}  {n}/{n}  decalage {i+1-r}')
    else: print(f'ligne {r:2d} : non attribuee ({n} cellules-lettres)'+(' plusieurs titres' if r in a else ''))
u=[r for r in a if a[r][0] is not None]
print('lignes attribuees',len(u),'cellules',sum(a[r][1] for r in u))
random.seed(1); rows=list(K); keys=[(r,c) for r in rows for c in K[r] if c>=3]; vals=[K[r][c] for r,c in keys]; dist=collections.Counter()
for _ in range(2000):
    v=vals[:]; random.shuffle(v); S=collections.defaultdict(dict)
    for (r,c),x in zip(keys,v): S[r][c]=x
    dist[sum(1 for x in assign(S).values() if x[0] is not None)]+=1
print('temoin (cellules permutees, 2000, graine 1) : lignes attribuees',sorted(dist.items()))
