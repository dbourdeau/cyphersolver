"""Annealed substitution: every sign = one letter; signs listed in AMB may be either of several letters at each place.
Clear Arabic before and after each run is given to the 4-letter model as context."""
from hmm import *
from numba import njit,prange
import sys
CTX={'06':('يعقداذاداخلتعليه',''),'07':('','واللهاعلم'),'09':('يحميالقلعيويطفيفيما',''),'14':('ثلثينيومافيالشمس',''),'17':('','واللهاعلم'),
 '18':('والزاجالاخضرويقطر',''),'23':('','واللهاعلم'),'25':('غمرهخلالخمرهويوقدعليه',''),'r4':('','والحمهعليهواللهاعلم')}
def lm4(C,w):
    c4=np.zeros((L,)*4)
    for f,a in C.items(): np.add.at(c4,(a[:-3],a[1:-2],a[2:-1],a[3:]),w[f])
    c3=c4.sum(0);c2=c3.sum(0);c1=c2.sum(0);p1=(c1+1)/(c1.sum()+L)
    p2=(c2+10*p1)/(c2.sum(1,keepdims=True)+10); p3=(c3+8*p2[None])/(c3.sum(2,keepdims=True)+8)
    return np.log((c4+6*p3[None])/(c4.sum(3,keepdims=True)+6)).astype(np.float32),p1
def load(fn='transcription.txt',drop=()):
    """returns list: >=0 sign index, <=-2 fixed letter -(l+2), -1 break"""
    names=[];seq=[]
    for l in open(fn):
        h,*t=l.split(); a,b=CTX.get(h,('',''))
        if a or h=='22' and 0: seq.append(-1); seq+= [-(c+2) for c in norm(a)]
        for x in t:
            if x=='|': seq.append(-1); continue
            if x in drop: continue
            if x not in names: names.append(x)
            seq.append(names.index(x))
        if b: seq+=[-(c+2) for c in norm(b)]; seq.append(-1)
    return np.array(seq,dtype=np.int64),names
@njit(fastmath=True)
def score(seq,m,amb,na,Q):
    # Viterbi over ambiguous signs; state = last three letters, at most 64 live paths
    n=1; s=np.zeros(256,dtype=np.float32); h=np.zeros((256,3),dtype=np.int64); h[0]=-1
    s2=np.zeros(256,dtype=np.float32); h2=np.zeros((256,3),dtype=np.int64); tot=0.0
    for x in seq:
        if x==-1:
            b=s[0]
            for i in range(1,n): b=max(b,s[i])
            tot+=b; n=1; s[0]=0; h[0,0]=h[0,1]=h[0,2]=-1; continue
        k=1; fixed=-1
        if x<=-2: fixed=-x-2
        elif na[x]>0: k=na[x]
        n2=0
        for i in range(n):
            for j in range(k):
                c=fixed if fixed>=0 else (amb[x,j] if na[x]>0 else m[x])
                v=s[i]
                if h[i,0]>=0: v+=Q[h[i,0],h[i,1],h[i,2],c]
                f=-1
                for q in range(n2):
                    if h2[q,0]==h[i,1] and h2[q,1]==h[i,2] and h2[q,2]==c: f=q; break
                if f>=0: s2[f]=max(s2[f],v)
                else: h2[n2,0]=h[i,1];h2[n2,1]=h[i,2];h2[n2,2]=c;s2[n2]=v;n2+=1
        n=n2
        for i in range(n): s[i]=s2[i]; h[i,0]=h2[i,0];h[i,1]=h2[i,1];h[i,2]=h2[i,2]
    b=s[0]
    for i in range(1,n): b=max(b,s[i])
    return tot+b
@njit(parallel=True,fastmath=True)
def anneal(seq,K,amb,na,Q,p1,fq,R,steps,seed,lam):
    best=np.zeros(R); M=np.zeros((R,K),dtype=np.int64)
    N=fq.sum()
    for r in prange(R):
        np.random.seed(seed+r); m=np.random.randint(0,L,K); u=np.zeros(L)
        for k in range(K): u[m[k]]+=fq[k]
        def_pen=0.0
        for c in range(L): def_pen-=lam*(u[c]-N*p1[c])**2/(N*p1[c]+1)
        cur=score(seq,m,amb,na,Q)+def_pen; b=cur; bm=m.copy()
        for it in range(steps):
            T_=6.0*(0.25/6.0)**(it/steps); k=np.random.randint(K)
            if na[k]>0: continue
            k2=-1; o=m[k]
            if np.random.random()<.35:
                k2=np.random.randint(K)
                if na[k2]>0 or m[k2]==o: continue
                m[k]=m[k2]; m[k2]=o
            else: m[k]=np.random.randint(L)
            u[:]=0; pen=0.0
            for q in range(K): u[m[q]]+=fq[q]
            for c in range(L): pen-=lam*(u[c]-N*p1[c])**2/(N*p1[c]+1)
            v=score(seq,m,amb,na,Q)+pen
            if v>=cur or np.random.random()<np.exp((v-cur)/T_):
                cur=v
                if v>b: b=v; bm=m.copy()
            else:
                if k2>=0: m[k2]=m[k]
                m[k]=o
        best[r]=b; M[r]=bm
    return best,M
def setup(names,ambd):
    K=len(names); amb=np.zeros((K,4),dtype=np.int64); na=np.zeros(K,dtype=np.int64)
    for s,ls in ambd.items():
        if s in names:
            i=names.index(s); na[i]=len(ls)
            for j,c in enumerate(ls): amb[i,j]=I[c]
    return amb,na
def freq(seq,K,na):
    f=np.zeros(K); 
    for x in seq:
        if x>=0 and na[x]==0: f[x]+=1
    return f
def shuf(seq,rng):
    q=seq.copy(); i=np.where(q>=0)[0]; q[i]=rng.permutation(q[i]); return q
def p1x(p1,ambd,na):
    p=p1.copy()
    for ls in ambd.values():
        for c in ls: p[I[c]]*=.15 if len(ls)>1 else 1
    return p/p.sum()
