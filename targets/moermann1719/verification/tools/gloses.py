# gloses d'epoque de l'image 28 contre la cle S ; 200 cles melangees, graine 1
import sys,random; sys.path.insert(0,'outils')
from lire import *
K={r[0]:r[1] for r in (l.split('\t')[:2] for l in open('corpus/cle-S.tsv',encoding='utf-8').read().splitlines()) }
A,B=lire('copies/c-a.txt')['W136_028D'],lire('copies/c-b.txt')['W136_028D']; R=[]
for x,y in aligner(A,B):
    if '#' in (x,y) or None in (x,y) or not x[1].strip('?'): continue
    n=commun(x,y); R.append((n,norm(x[1]),norm(y[1])))
ok=lambda K:sum(K.get(n) is not None and norm(K[n])==a==b for n,a,b in R)
d=[r for r in R if r[0] in K]; print('gloses',len(R),'avec valeur S',len(d),'accord',ok(K),'autres',[(r,K.get(r[0])) for r in R if not(r[0] in K and norm(K[r[0]])==r[1]==r[2])])
g=random.Random(1);v=list(K.values());m=0
for _ in range(200): g.shuffle(v); m=max(m,ok(dict(zip(K,v))))
print('meilleur de 200 temoins',m)
