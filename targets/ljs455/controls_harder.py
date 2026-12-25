import sys
from sa import *
from numba import set_num_threads
mode=sys.argv[1]; set_num_threads(6); C=corpus()
Tt=C['jawbari'][-60000:].copy()
if mode!='orig': C['jawbari']=C['jawbari'][:-60000]
Q,p1=lm4(C,dict(jaldaki=1,jawbari=2,biruni=1,mansuri=1)); R,S,lam=8,30000,.5
seq,names=load(); K=len(names); n=int((seq>=0).sum())
def best(q,Kq):
    z=np.zeros(Kq,dtype=np.int64); b,M=anneal(q,Kq,np.zeros((Kq,4),dtype=np.int64),z,Q,p1,freq(q,Kq,z),R,S,1,lam); return b.max(),M[b.argmax()]
def ps(q,keep,rng):
    q=q.copy(); i=np.array([j for j in range(len(q)) if q[j]>=0 and q[j] not in keep]); q[i]=rng.permutation(q[i]); return q
def test(q,Kq,keep,ns,seed):
    r,M=best(q,Kq); rng=np.random.default_rng(seed); sh=np.array([best(ps(q,keep,rng),Kq)[0] for _ in range(ns)]); return r,sh.max(),(r-sh.mean())/sh.std(),(sh>=r).sum()+1,M
if mode=='orig' or mode=='held': 
    r=test(seq,K,[names.index('A'),names.index('H')],30,5); print(mode,'REAL %.1f max %.1f z %.2f rank %d/31'%r[:4],flush=True)
rng=np.random.default_rng(777)
for rep in range(12):
    noise=(0,.06,.12)[rep%3]; s0=rng.integers(0,len(Tt)-n); x=Tt[s0:s0+n]
    order=[int(c) for c in np.argsort(-np.bincount(x,minlength=L)) if (x==c).any()]; hom={c:1 for c in order}
    for j in range(max(0,K-len(order))): hom[order[2+j%10]]+=1
    sc=.45 if mode!='hard' else .9
    lab=[(int(c),min(int(rng.exponential(sc)),hom[int(c)]-1)) for c in x]; u=list(dict.fromkeys(lab)); q=np.array([u.index(v) for v in lab])
    m=rng.random(n)<noise; q[m]=rng.permutation(q)[m]; s2=seq.copy(); s2[s2>=0]=q
    keep=[k for k,v in enumerate(u) if v[0] in (I['ا'],I['ل'])]; r=test(s2,len(u),keep,20,rep); g=r[4]
    print(mode,'noise',noise,'classes',len(u),'kept',round(float(np.isin(q,keep).mean()),2),'real %.1f max %.1f z %.2f rank %d/21'%r[:4],'right %.2f'%np.mean(g[q]==x),flush=True)
