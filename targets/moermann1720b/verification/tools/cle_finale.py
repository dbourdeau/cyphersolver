import sys; sys.path.insert(0,'outils')
from lire import *
from collections import Counter, defaultdict
PUB={}
for l in open('corpus/cle-mirandola1723.tsv',encoding='utf-8').read().splitlines()[1:]: r=l.split('\t'); PUB[r[0]]=(r[1],r[2])
C=defaultdict(Counter); S=defaultdict(Counter); W=defaultdict(set)
for q in ('g1','g2'):
    x,y=lire(f'copies/{q}-a.txt'),lire(f'copies/{q}-b.txt')
    for p in x:
        for a,b in aligner(x[p],y.get(p,[])):
            n=commun(a,b)
            if not n: continue
            if a[1] or b[1]:
                if norm(a[1]) and norm(a[1])==norm(b[1]): C[n][a[1].strip('?')]+=1; W[n].add(p)
                else: S[n][(a[1],b[1],p)]+=1
if __name__=='__main__':
    print('NOUVELLES (absentes de la cle publiee)')
    for n in sorted(C,key=int):
        if n not in PUB: print(n,dict(C[n]),end=' | ')
    print('\nDIFFERENTES')
    for n in sorted(C,key=int):
        if n in PUB and any(norm(g)!=norm(PUB[n][0]) for g in C[n]): print(n,PUB[n],dict(C[n]))
    print('SEULEMENT EN DESACCORD')
    for n in sorted(S,key=int):
        if n not in C: print(n,PUB.get(n),[f'{a}/{b} {p[5:]}' for a,b,p in S[n]])
