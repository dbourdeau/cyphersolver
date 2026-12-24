"""Homophonic anneal of Codex 545 (units: 2, 4, a single; everything else in twos) with a same-size control.
python codex545_solve.py real|A|BC|ctrl|ctrlnom [restarts] [iters] ; LM = it-cinquecento order 5 without spaces (lang/)."""
import sys,json,os,numpy as np
from numba import njit
from collections import Counter
from codex545_second import A,B,C
CY='C:/Users/dbour/cypher/lang/'
LP=np.load(CY+'cache/it-cinquecento.o5.ns.npy'); AL='abcdefghiklmnopqrstuwxyz'; K=len(AL)
def tk(X):
    s=''.join(X); i=0;o=[]
    while i<len(s):
        if s[i]=='?': i+=1; continue
        n=1 if s[i] in '24a' else 2
        t=s[i:i+n]
        if '?' in t: i+=n; continue
        o.append(t); i+=n
    return o
@njit(cache=True)
def full(x,key,LP,K):
    s=0.0; n=len(x)
    for i in range(4,n):
        s+=LP[(((key[x[i-4]]*K+key[x[i-3]])*K+key[x[i-2]])*K+key[x[i-1]])*K+key[x[i]]]
    return s
W=1.0
@njit(cache=True)
def pen(cn,uni,n):
    s=0.0
    for i in range(len(cn)):
        if cn[i]>0: s+=cn[i]*np.log(cn[i]/(n*uni[i]))
    return s
@njit(cache=True)
def anneal(x,nt,LP,K,uni,iters,T0,T1,seed):
    np.random.seed(seed); n=len(x)
    key=np.zeros(nt,np.int64)
    cu=np.cumsum(uni)
    for t in range(nt): key[t]=min(K-1,np.searchsorted(cu,np.random.random()))
    # occurrence windows
    cnt=np.zeros(nt+1,np.int64)
    mark=np.full(n,-1,np.int64)
    pos=np.zeros((nt,n),np.int64); npos=np.zeros(nt,np.int64)
    for t in range(nt):
        for i in range(n):
            if x[i]==t:
                for j in range(i,min(n,i+5)):
                    if j>=4 and mark[j]!=t: mark[j]=t; pos[t,npos[t]]=j; npos[t]+=1
    occ=np.zeros(nt,np.int64)
    for i in range(n): occ[x[i]]+=1
    cn=np.zeros(K,np.int64)
    for t in range(nt): cn[key[t]]+=occ[t]
    # letter-count penalty (n * KL from Italian) keeps the key from collapsing on one letter
    cur=full(x,key,LP,K)-W*pen(cn,uni,n); best=cur; bk=key.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        t=np.random.randint(nt); old=key[t]; t2=-1; old2=0
        if np.random.random()<0.7: new=min(K-1,np.searchsorted(cu,np.random.random()))
        else: t2=np.random.randint(nt); new=key[t2]; old2=new
        if new==old: continue
        d=W*pen(cn,uni,n)
        for q in range(2):
            if q==1:
                key[t]=new
                if t2>=0: key[t2]=old
                cn[old]-=occ[t]; cn[new]+=occ[t]
                if t2>=0: cn[new]-=occ[t2]; cn[old]+=occ[t2]
                d-=W*pen(cn,uni,n)
            sg=-1.0 if q==0 else 1.0
            for a in range(npos[t]):
                i=pos[t,a]; d+=sg*LP[(((key[x[i-4]]*K+key[x[i-3]])*K+key[x[i-2]])*K+key[x[i-1]])*K+key[x[i]]]
            if t2>=0:
                for a in range(npos[t2]):
                    i=pos[t2,a]; dup=False
                    for z in range(i-4,i+1):
                        if x[z]==t: dup=True;break
                    if not dup: d+=sg*LP[(((key[x[i-4]]*K+key[x[i-3]])*K+key[x[i-2]])*K+key[x[i-1]])*K+key[x[i]]]
        if d>=0 or np.random.random()<np.exp(d/T):
            cur+=d
            if cur>best: best=cur; bk=key.copy()
        else:
            key[t]=old
            if t2>=0: key[t2]=old2
            cn[old]+=occ[t]; cn[new]-=occ[t]
            if t2>=0: cn[new]+=occ[t2]; cn[old]-=occ[t2]
    return best,bk
def letters(t): return ''.join(c for c in t.lower().replace('v','u').replace('j','i') if c in AL)
TXT=open(CY+'corpora/it-relazioni.txt',encoding='utf8').read()
UNI=np.array([Counter(letters(TXT[:2000000]))[c]+1 for c in AL],float); UNI/=UNI.sum()
def control(n,counts,seed,nom=0.0):
    """Italian of the same length, homophones given out so that the unit frequencies resemble the real ones;
    nom = share of units that are extra random code groups (words)."""
    r=np.random.default_rng(seed); p=r.integers(3000000,len(TXT)-20000)
    pt=letters(TXT[p:p+8000])[:n]
    f=Counter(pt); types=sorted(counts,reverse=True); slot={c:[] for c in AL}; load={c:0 for c in AL}
    need=dict(f)
    for v in types:
        c=max(need,key=lambda q:need[q]/(1+len(slot[q])*0.0)); slot[c].append(v); need[c]-=v
    for c in f:
        if not slot[c]: slot[c].append(1)
    ids={};out=[]
    for c in pt:
        w=np.array(slot[c],float); h=r.choice(len(w),p=w/w.sum()); out.append(ids.setdefault((c,h),len(ids)))
    if nom:
        for i in range(n):
            if r.random()<nom: out[i]=len(ids)+int(r.integers(max(1,int(len(ids)*.3))))
        u={}; out=[u.setdefault(q,len(u)) for q in out]
    return np.array(out),pt
def solve(x,R,I,truth=None):
    nt=int(x.max())+1; res=[]
    for s in range(R):
        b,k=anneal(x,nt,LP,K,UNI,I,12.0,0.8,s+1); res.append((b/(len(x)-4),k))
    res.sort(key=lambda z:-z[0]); d=''.join(AL[res[0][1][i]] for i in x)
    print('units',len(x),'types',nt,'per char, all restarts:',' '.join(f'{z[0]:.3f}' for z in res[:8]))
    if truth: print('  letters right: %.1f%%'%(100*np.mean([a==b for a,b in zip(d,truth)])),' true score %.3f'%(full(np.array([AL.index(c) for c in truth]),np.arange(K),LP,K)/(len(x)-4)))
    # agreement between the best two restarts = a truth-free sign of convergence
    d2=''.join(AL[res[1][1][i]] for i in x); print('  best two restarts agree on %.0f%% of units'%(100*np.mean([a==b for a,b in zip(d,d2)])))
    print('  ',d[:300]); return res[0]
if __name__=='__main__':
    m=sys.argv[1]; R=int(sys.argv[2]) if len(sys.argv)>2 else 8; I=int(sys.argv[3]) if len(sys.argv)>3 else 1000000
    real=tk({'A':A,'BC':B+C}.get(m,A+B+C)); u={}; x=np.array([u.setdefault(t,len(u)) for t in real])
    if m in('real','A','BC'):
        b=solve(x,R,I); print({t:AL[b[1][i]] for t,i in u.items()})
    else:
        for s in range(3): y,pt=control(len(x),list(Counter(real).values()),s,0.15 if m=='ctrlnom' else 0); print('control',s); solve(y,R,I,pt if m=='ctrl' else ''.join(pt))
