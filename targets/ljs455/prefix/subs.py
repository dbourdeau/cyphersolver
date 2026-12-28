import numpy as np, itertools
from prep import *
t=''.join(open(f'corpus/{n}.let',encoding='utf8').read()[:300000] for n in ['jaldaki','jawbari','mansuri'])
a=np.array([IX[c] for c in t]); n=len(a)
f=np.bincount(a,minlength=28)/n
B1=np.zeros((28,28));np.add.at(B1,(a[:-1],a[1:]),1/n)
B2=np.zeros((28,28));np.add.at(B2,(a[:-2],a[2:]),1/n)
print(sorted([(round(x,3),AL[i]) for i,x in enumerate(f)],reverse=True))
top=[i for i in np.argsort(-f)[:16]]
res=[]
for k in range(1,6):
  for S in itertools.combinations(top,k):
    F=f[list(S)].sum()
    if .24<=F<=.35:
      ix=np.ix_(S,S); g1=B1[ix].sum()/F; g2=B2[ix].sum()/F
      res.append((g1,g2,F,''.join(AL[i] for i in S)))
res.sort(); print(len(res))
for r in res[:25]: print('adj %.3f d2 %.3f f %.3f %s'%r)
res.sort(key=lambda r:-r[1])
for r in res[:15]: print('adj %.3f d2 %.3f f %.3f %s'%r)
print('sets',len(res),'| adj<=.14: max d2 %.3f'%max(r[1] for r in res if r[0]<=.14),'| d2>=.35: min adj %.3f'%min(r[0] for r in res if r[1]>=.35),'| d2>=.33: min adj %.3f'%min(r[0] for r in res if r[1]>=.33))
