"""HMM decipherment: hidden letters with a trigram model, free emissions, so one sign may stand for two letters."""
import re,sys,numpy as np,time
from numba import njit,prange,set_num_threads
AL='ابتثجحخدذرزسشصضطظعغفقكلمنهوي'; I={c:i for i,c in enumerate(AL)}; L=28
T=str.maketrans({'أ':'ا','إ':'ا','آ':'ا','ٱ':'ا','ى':'ي','ة':'ه','ؤ':'و','ئ':'ي'})
def norm(s): return [I[c] for c in s.translate(T) if c in I]
def corpus():
    out={}
    for f in ('jaldaki','jawbari','biruni','mansuri'):
        t=open(f'corpus/{f}.txt',encoding='utf-8').read().split('#META#Header#End#')[-1]
        out[f]=np.array(norm(re.sub(r'ms\w+|PageV\w+|[#~|%]','',t)),dtype=np.int64)
    return out
def lm(C,w):
    c3=np.zeros((L,L,L))
    for f,a in C.items(): np.add.at(c3,(a[:-2],a[1:-1],a[2:]),w[f])
    c2=c3.sum(0); c1=c2.sum(0); p1=c1/c1.sum()
    p2=(c2+20*p1)/(c2.sum(1,keepdims=True)+20)
    return p1,p2,(c3+10*p2[None])/(c3.sum(2,keepdims=True)+10)
@njit(cache=True,fastmath=True)
def fb(o,st,p1,p2,p3,E,cnt,post):
    n=len(o); al=np.zeros((n,L,L)); be=np.zeros((n,L,L)); sc=np.zeros(n); ll=0.0
    for t in range(n):       # state (prev,cur); a segment start forgets the past
        s=0.0
        for b in range(L):
            for c in range(L):
                if t==0 or st[t]==1: v=p1[b]*p2[b,c]*1.0
                else:
                    v=0.0
                    for a in range(L): v+=al[t-1,a,b]*p3[a,b,c]
                v*=E[c,o[t]]; al[t,b,c]=v; s+=v
        al[t]/=s; sc[t]=s; ll+=np.log(s)
    for t in range(n-1,-1,-1):
        if t==n-1 or st[t+1]==1: be[t]=1.0
        else:
            for a in range(L):
                for b in range(L):
                    v=0.0
                    for c in range(L): v+=p3[a,b,c]*E[c,o[t+1]]*be[t+1,b,c]
                    be[t,a,b]=v/sc[t+1]
        for b in range(L):
            for c in range(L):
                g=al[t,b,c]*be[t,b,c]; cnt[c,o[t]]+=g; post[t,c]+=g
    return ll
@njit(parallel=True,cache=True)
def em(o,st,p1,p2,p3,K,R,iters,seed,conc,fix):
    LLs=np.zeros(R); P=np.zeros((R,len(o),L)); Es=np.zeros((R,L,K))
    fq=np.zeros(K)
    for x in o: fq[x]+=1
    fq/=len(o)
    for r in prange(R):
        np.random.seed(seed+r); E=np.zeros((L,K))
        for c in range(L):
            for k in range(K): E[c,k]=fq[k]*np.exp(1.2*np.random.randn())+1e-6
            E[c]/=E[c].sum()
        for it in range(iters):
            cnt=np.zeros((L,K)); post=np.zeros((len(o),L)); ll=fb(o,st,p1,p2,p3,E,cnt,post)
            if it==iters-1: LLs[r]=ll; P[r]=post; Es[r]=E; break
            temp=max(0.0,1.0-it/(0.6*iters))
            # sparse prior: each SIGN should belong to few letters; annealed noise at the start
            for k in range(K):
                s=cnt[:,k].sum()+1e-9
                for c in range(L):
                    q=cnt[c,k]/s; cnt[c,k]=cnt[c,k]*(q**(conc*(1-temp)))*np.exp(0.6*temp*np.random.randn())
            for c in range(L): 
                z=0.0
                for k in range(K): z+=cnt[c,k]+0.02*fq[k]
                for k in range(K): E[c,k]=(cnt[c,k]+0.02*fq[k])/z
    return LLs,P,Es
