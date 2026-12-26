# mesure 3 : cle gelee contre les gloses des vues 129 et suivantes (Wien 154)
import sys,random; sys.path.insert(0,'outils')
from lire import *
from collections import Counter,defaultdict
K={r[0]:(norm(r[1].split('/')[0]),r[2]) for r in (l.split('\t') for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:])}
x,y=lire('copies/g-a.txt'),lire('copies/g-b.txt'); V=sys.argv[1].split(','); x={p:v for p,v in x.items() if p[5:8] in V}; y={p:v for p,v in y.items() if p[5:8] in V}; P=[];des=[];com=na=nb=0
for p in x: na+=sum(t!='#' for t in x[p])
for p in y: nb+=sum(t!='#' for t in y[p])
for p in x:
    for a,b in aligner(x[p],y.get(p,[])):
        n=commun(a,b)
        if not n: continue
        com+=1; g,h=norm(a[1]),norm(b[1])
        if g and g==h: P.append((n,g,p))
        elif g or h: des.append((n,a[1],b[1],p))
print('nombres communs',com,'copies',na,nb,'; gloses d accord',len(P),'en desaccord',len(des))
S=[(n,g) for n,g,_ in P if n in K and K[n][1]!='D']; ks=[n for n in K if K[n][1]!='D']
f=lambda V:sum(V[n]==g for n,g in S); R=f({n:K[n][0] for n in ks}); rnd=random.Random(1); T=[]
for _ in range(200):
    v=[K[n][0] for n in ks]; rnd.shuffle(v); T.append(f(dict(zip(ks,v))))
print('S',R,'sur',len(S),int(1000*R/len(S))/1000,'meilleur temoin',int(1000*max(T)/len(S))/1000,'REUSSITE' if len(S)>=60 and R/len(S)>=.8 and R/len(S)>=max(T)/len(S)+.3 else 'ECHEC')
print('ecarts',Counter((n,g,K[n][0]) for n,g in S if K[n][0]!=g).most_common())
print('valeurs D, gloses d accord',dict(Counter((n,g,K[n][0]) for n,g,_ in P if n in K and K[n][1]=='D')),'\n   en desaccord',[(n,a,b,K[n][0],p) for n,a,b,p in des if n in K and K[n][1]=='D'])
new=defaultdict(Counter)
for n,g,p in P:
    if n not in K: new[n][g]+=1
print('nouveaux',{n:dict(c) for n,c in sorted(new.items(),key=lambda t:int(t[0]))}); print('nouveaux en desaccord',[(n,a,b,p) for n,a,b,p in des if n not in K])
print('deja en cle, desaccord',[(n,a,b,K[n][0]) for n,a,b,p in des if n in K and K[n][1]!='D'])
