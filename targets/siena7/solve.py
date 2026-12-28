"""Homophonic annealer with an optional null value (numba). python solve.py TOK restarts iters fix=S:l,.. klw=1 null=3.0 seed=1"""
import sys, os, re, collections
import numpy as np, numba as nb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
from lang import lm
a=[x for x in sys.argv[1:] if '=' not in x]; o=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x)
R=int(a[1]); IT=int(a[2]); K=int(o.get('order',4))
M=lm.load(o.get('model','it-cinquecento'),order=K,spaces=False); A=len(M.alpha)
lp=np.asarray(M.lp,dtype=np.float64).ravel()
runs=[]
for l in open(a[0],encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    for p in re.split(r'\[[^\]]*\]',l):
        t=[x for x in p.split() if x!='.']
        if t: runs.append(t)
signs=sorted({s for r in runs for s in r}); si={s:i for i,s in enumerate(signs)}; S=len(signs)
seq=[]
for r in runs: seq+=[si[s] for s in r]+[-1]
seq=np.array(seq); cnt=np.array([(seq==i).sum() for i in range(S)],float); N=int(cnt.sum())
P=dict(a=11.4,e=11.5,i=9.8,o=9.8,n=7,r=6.6,l=6.2,t=6.0,s=5.3,c=4.4,d=4.0,u=5,m=3,p=3,g=1.7,h=1.3,f=1.1,b=1,q=.6,z=.6,y=.05,x=.1,k=.02)
fr=np.full(A,1e-4)
for c,v in P.items():
    if c in M.index: fr[M.index[c]]=v/100
fr/=fr.sum()
letters=np.array([M.index[c] for c in 'abcdefghilmnopqrstuz' if c in M.index]); NULL=A
fixed=np.full(S,-1)
for kv in o.get('fix','').split(','):
    if ':' in kv:
        g,c=kv.rsplit(':',1); fixed[si[g]]=NULL if c=='_' else M.index[c]
@nb.njit(cache=True)
def score(key,seq,lp,A,K,cnt,fr,N,klw,npen):
    s=0.0; ctx=0; n=0; mod=A**(K-1); nn=0
    ob=np.zeros(A+1)
    for x in seq:
        if x<0: ctx=0;n=0;continue
        v=key[x]
        if v==A: nn+=1; continue
        ctx=(ctx%mod)*A+v; n+=1
        if n>=K: s+=lp[ctx]
        elif n>1: s+=-2.6
        else: s+=-2.8
    T=0.0
    for i in range(len(key)): ob[key[i]]+=cnt[i]
    T=N-nn
    kl=0.0
    for j in range(A):
        if ob[j]>0: kl+=ob[j]*np.log(ob[j]/T/fr[j])
    return s-klw*kl-npen*nn
@nb.njit(cache=True)
def anneal(seed,IT,seq,lp,A,K,cnt,fr,N,klw,npen,fixed,letters,usenull):
    np.random.seed(seed); S=len(fixed); key=np.zeros(S,np.int64)
    for i in range(S): key[i]=fixed[i] if fixed[i]>=0 else letters[np.random.randint(len(letters))]
    free=np.array([i for i in range(S) if fixed[i]<0])
    cur=score(key,seq,lp,A,K,cnt,fr,N,klw,npen); best=cur; bk=key.copy()
    for it in range(IT):
        T=8.0*(0.25/8.0)**(it/IT)
        i=free[np.random.randint(len(free))]; oi=key[i]; j=-1; oj=0
        if np.random.random()<0.7:
            if usenull and np.random.random()<0.05: key[i]=A
            else: key[i]=letters[np.random.randint(len(letters))]
        else:
            j=free[np.random.randint(len(free))]; oj=key[j]; key[i],key[j]=oj,oi
        s=score(key,seq,lp,A,K,cnt,fr,N,klw,npen)
        if s>=cur or np.random.random()<np.exp((s-cur)/T):
            cur=s
            if s>best: best=s; bk=key.copy()
        else:
            key[i]=oi
            if j>=0: key[j]=oj; key[i]=oi
    return best,bk
@nb.njit(parallel=True,cache=True)
def many(R,seed,IT,seq,lp,A,K,cnt,fr,N,klw,npen,fixed,letters,usenull):
    sc=np.zeros(R); ks=np.zeros((R,len(fixed)),np.int64)
    for r in nb.prange(R):
        b,k=anneal(seed*1000+r,IT,seq,lp,A,K,cnt,fr,N,klw,npen,fixed,letters,usenull); sc[r]=b; ks[r]=k
    return sc,ks
sc,ks=many(R,int(o.get('seed',1)),IT,seq,lp,A,K,cnt,fr,N,float(o.get('klw',0.7)),float(o.get('null',2.6)),fixed,letters,o.get('usenull','1')=='1')
al=list(M.alpha)+['_']
def show(k): return ' | '.join(''.join(al[k[si[x]]] for x in r) for r in runs)
od=np.argsort(-sc)
for z in od[:int(o.get('top',4))]: print(round(sc[z],1),show(ks[z]),'\n')
top=od[:max(8,R//10)]
print('consensus (top %d):'%len(top))
print(' '.join('%s(%d)=%s'%(signs[i],cnt[i],','.join('%s%d'%(al[v],c) for v,c in collections.Counter(ks[top,i]).most_common(3))) for i in np.argsort(-cnt)))
