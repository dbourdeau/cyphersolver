import hom as h2,random,collections,numpy as np,json,re
D=h2.load(); fl=lambda x:[t for l in x for t in l]; B=fl(D['B']); A_=fl(D['A'])
r=random.Random(3); T=h2.T
for ln in(630,):
    pt=T[3000000:3000000+ln]; ks={c:[f'{c}{j}' for j in range(4)] for c in h2.A}; ct=[r.choices(ks[c],[8,1,.5,.2])[0] for c in pt]
    for lam in(1.5,.5):
        o=h2.solve(ct,8,3000000,lam=lam); print('control uk',ln,len(set(ct)),lam,[round(x[0],3) for x in o],sum(o[0][1][t]==c for t,c in zip(ct,pt))/ln)
for lam in(.5,1):
  for nm,t in(('B',B),('A',A_)):
    o=h2.solve(t,16,6000000,lam=lam); print(nm,lam,[round(x[0],3) for x in o[:6]]); print('  ',''.join(o[0][1][x] for x in t)[:400],flush=True)
