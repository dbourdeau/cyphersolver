# how good is the "model agrees with the hand reading" check under V's conditions?
# unseen writer; 68% of running words coded; of the coded words 55% read right, 20% read wrong, 25% unread. each word is tested with itself hidden
from gpu import *
import sys
FUN=set(open('vlib.py',encoding='utf-8').read().split("FUN=set('")[1].split("'")[0].split());CONT=torch.tensor([w not in FUN for w in CAND])
R=[];t=time.time()
for A,sd in (('Y7',1),('FL',2),('CH',3),('Ch.',4),('Y7',5)):
    rng=random.Random(sd);S=[[w for w in b.replace("'","' ").replace('.',' ').replace(',',' ').replace('-',' ').split()][:40] for _,a,b in D if a==A];rng.shuffle(S);S=S[:56]
    c=collections.Counter(w for s in S for w in s);N=sum(c.values());el=[w for w,n in c.items() if n>=2 and w in IX and len(w)>1];rng.shuffle(el);el.sort(key=lambda w:-c[w]*rng.uniform(.4,1))
    kn={};tot=0
    for w in el:
        if tot>.68*N:break
        kn[w]=None;tot+=c[w]
    ws=list(kn);hyp={}
    for w in ws:
        u=rng.random()
        if u<.55:kn[w]=w
        elif u<.75:
            pool=[z for z in el if z!=w and (z in FUN)==(w in FUN)] or el;kn[w]=rng.choice(pool)
    T=[w for w in ws if kn[w] and c[w]>=3];Q=[];J=[]
    for w in T:
        a0=len(Q)
        for s in S:
            for i,y in enumerate(s):
                if y==w and len(Q)-a0<12:Q.append(enc([None if z==w else kn.get(z,z) for z in s]+['.'],i))
        J.append((a0,len(Q)))
    L=scores(Q)
    for w,(a,b) in zip(T,J):
        sc=L[a:b].mean(0)*c[w]-.7*(c[w]-1)*P0;h=kn[w]
        if h not in FUN:sc=sc.masked_fill(~CONT,-1e9)
        k=IX[h];rk=int((sc>sc[k]).sum())+1;R.append((h==w,rk,c[w],h not in FUN))
    print(A,'coded %.2f'%(tot/N),len(T),'%.0fs'%(time.time()-t),flush=True)
for nm,sel in(('all',lambda r:1),('content words',lambda r:r[3])):
    g=[r for r in R if r[0] and sel(r)];b=[r for r in R if not r[0] and sel(r)]
    print(nm,'right readings',len(g),'wrong',len(b))
    for lo,hi in((1,1),(2,3),(4,10),(11,30),(31,100),(101,9999)):print('  rank %d-%d: right %.0f%%  wrong %.0f%%'%(lo,hi,100*sum(lo<=r[1]<=hi for r in g)/len(g),100*sum(lo<=r[1]<=hi for r in b)/max(1,len(b))))
json.dump(R,open('cal2.json','w'))
