"""Homophonic annealer with a null value. usage: hom2.py stream init_key|- restarts iters seed [T0]
init_key like '3=h 4=r ...' file; values a-z or '_' for null."""
import sys, os, math, random, re
import numpy as np
import hom
from hom import lm, REPO
NULLCOST=float(os.environ.get('NULLCOST','-2.4')); LAM=float(os.environ.get('LAM','0.6'))
class S2:
    def __init__(self, items, sidx, M):
        self.M=M; self.k=M.order; self.A=M.A
        self.sign=np.array([sidx[it[1]] if it[0]=='c' else -1 for it in items])
        self.fixed=np.array([M.index[it[1]] if it[0]=='p' else -1 for it in items])
        self.isc=self.sign>=0
        corp=lm.norm(open(REPO+'/lang/corpora/la-gutenberg.txt',encoding='utf8',errors='ignore').read()[:3000000],'latin',spaces=False)
        e=np.bincount(M.encode(corp),minlength=self.A).astype(float)+1; self.p=e/e.sum()
    def plain(self,key):
        x=self.fixed.copy(); x[self.isc]=key[self.sign[self.isc]]; return x
    def parts(self,key):
        x=self.plain(key); keep=x<self.A; y=x[keep]; k=self.k
        ctx=np.zeros(len(y)-k+1,dtype=np.int64)
        for j in range(k): ctx=ctx*self.A+y[j:len(y)-k+1+j]
        l=float(self.M.lp[ctx].sum())
        c=x[self.isc]; nn=int((c==self.A).sum()); c=c[c<self.A]
        obs=np.bincount(c,minlength=self.A); exp=self.p*len(c)
        chi=float((((obs-exp)**2)/exp).sum())
        return l,nn,chi,len(y)
    def score(self,key):
        l,nn,chi,n=self.parts(key); return l+NULLCOST*nn-LAM*chi
def anneal(S,nsym,iters,rnd,T0,T1=0.8,init=None):
    A=S.A
    key=np.array([rnd.randrange(A) for _ in range(nsym)]) if init is None else init.copy()
    cur=S.score(key); best=cur; bestkey=key.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        if rnd.random()<0.8:
            s=rnd.randrange(nsym); old=key[s]; new=rnd.randrange(A+1)
            if new==old: continue
            key[s]=new; sc=S.score(key)
            if sc>cur or rnd.random()<math.exp((sc-cur)/T):
                cur=sc
                if cur>best: best=cur; bestkey=key.copy()
            else: key[s]=old
        else:
            s=rnd.randrange(nsym); t=rnd.randrange(nsym)
            if key[s]==key[t]: continue
            key[s],key[t]=key[t],key[s]; sc=S.score(key)
            if sc>cur or rnd.random()<math.exp((sc-cur)/T):
                cur=sc
                if cur>best: best=cur; bestkey=key.copy()
            else: key[s],key[t]=key[t],key[s]
    return best,bestkey
def render(items,key,sidx,M,words=None):
    out=[]
    for it in items:
        if it[0]=='c':
            v=key[sidx[it[1]]]; out.append(M.alpha[v] if v<M.A else '_')
        elif it[0]=='p': out.append(it[1].upper())
        else: out.append(' | ')
    return ''.join(out)
if __name__=='__main__':
    path,initf=sys.argv[1],sys.argv[2]; restarts=int(sys.argv[3]); iters=int(sys.argv[4]); seed=int(sys.argv[5]); T0=float(sys.argv[6]) if len(sys.argv)>6 else 12
    M=lm.load('la',order=5,spaces=False)
    items=hom.load_stream(path); syms,sidx,segs=hom.prepare(items,M); S=S2(items,sidx,M)
    init=None
    if initf!='-':
        init=np.zeros(len(syms),dtype=np.int64)
        for kv in open(initf).read().split():
            s,v=kv.split('='); init[sidx[s]]=M.A if v=='_' else M.index[v]
    rnd=random.Random(seed); allbest=(-1e18,None)
    for r in range(restarts):
        b,k=anneal(S,len(syms),iters,rnd,T0,init=init)
        l,nn,chi,n=S.parts(k)
        print(f'restart {r}: total {b:.1f} lm/char {l/n:.3f} nulls {nn} chi {chi:.0f}  '+' '.join(f'{s}={M.alpha[k[sidx[s]]] if k[sidx[s]]<M.A else "_"}' for s in syms),flush=True)
        if b>allbest[0]: allbest=(b,k)
    b,k=allbest
    print(render(items,k,sidx,M))
