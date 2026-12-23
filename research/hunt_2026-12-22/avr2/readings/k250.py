import random,sys,math
import numpy as np
from kuk import AL,lp,K,K3,X
from multiprocessing import Pool
A='nogюяь'
def T(a):
    n=len(a); P=np.full((n+1,)*3,-9.)
    for i in range(n):
        for j in range(n):
            for k in range(n): P[i,j,k]=max(-9,lp(a[i]+a[j]+a[k]))
    return P
def job(args):
    src,lo,hi,p,an=args; a=AL[an]; P=TT[an]; n=len(a)
    Y=np.array([x for x in src if lo<=x<=hi]); m=len(Y); idx=np.arange(m)%p; w=hi-lo+1-n+1
    rng=np.random.default_rng(1); b=(-99,)
    def s(k):
        v=Y-lo-k[idx]; v=np.where((v<0)|(v>=n),n,v); return P[v[:-2],v[1:-1],v[2:]].sum()/m
    for _ in range(12):
        k=rng.integers(0,max(w,1)+2,p); c=s(k); imp=True
        while imp:
            imp=False
            for j in rng.permutation(p):
                for q in range(0,w+2):
                    z=k.copy(); z[j]=q; d=s(z)
                    if d>c+1e-9: k,c,imp=z,d,True
        if c>b[0]: b=(c,k.tolist())
    v=Y-lo-np.array(b[1])[idx]
    return b[0],lo,hi,p,an,b[1],m,''.join(a[x] if 0<=x<n else '#' for x in v)
TT={k:T(AL[k]) for k in('nogюяь','std')}
if __name__=='__main__':
    src={'k':K,'x':X[:130]}[sys.argv[1]]
    J=[(src,lo,lo+w,p,an) for lo in range(10,32) for w in range(33,46,1) for p in (range(3,11) if sys.argv[1]=='k' else (7,)) for an in TT]
    with Pool(3) as q: R=sorted(q.imap_unordered(job,J,8),reverse=True)
    for r in R[:8]: print(r)
