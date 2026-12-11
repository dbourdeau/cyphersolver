"""Homophonic annealer for number tokens with a null value, German model. usage: hom_num.py stream restarts iters seed [T0]
stream: numbers = cipher tokens; [words] = clear context; | = break (code number or unread clear word)."""
import sys, os, math, random, re
import numpy as np
import pathlib
REPO=str(pathlib.Path(__file__).resolve().parents[3])   # the repository root
sys.path.insert(0, REPO)
from lang import lm
NULLCOST=float(os.environ.get('NULLCOST','-2.6')); LAM=float(os.environ.get('LAM','0.4')); MODEL=os.environ.get('MODEL','de-1640s'); NORM=os.environ.get('NORM','early')
def load(path):
    items=[]
    for tok in re.findall(r'\[[^\]]*\]|\||\d+', open(path,encoding='utf8').read()):
        if tok[0]=='[':
            for ch in lm.norm(tok[1:-1],NORM,spaces=False): items.append(('p',ch))
        elif tok=='|': items.append(('|',))
        else: items.append(('c',tok))
    return items
class S:
    def __init__(self, items, M):
        self.M=M; self.k=M.order; self.A=M.A
        self.syms=sorted({it[1] for it in items if it[0]=='c'},key=int); self.sidx={s:i for i,s in enumerate(self.syms)}
        items=[it for it in items if it[0]!='|']; self.items=items
        self.sign=np.array([self.sidx[it[1]] if it[0]=='c' else -1 for it in items])
        self.fixed=np.array([M.index[it[1]] if it[0]=='p' else -1 for it in items])
        self.isc=self.sign>=0
        M1=lm.load(MODEL,order=1,spaces=False); p=np.exp(M1.lp*math.log(10)) if M1.lp.max()<=0 and np.exp(M1.lp).sum()<0.99 else np.exp(M1.lp)
        self.p=p/p.sum()
    def plain(self,key):
        x=self.fixed.copy(); x[self.isc]=key[self.sign[self.isc]]; return x
    def parts(self,key):
        x=self.plain(key); y=x[x<self.A]; k=self.k
        ctx=np.zeros(len(y)-k+1,dtype=np.int64)
        for j in range(k): ctx=ctx*self.A+y[j:len(y)-k+1+j]
        l=float(self.M.lp[ctx].sum())
        c=x[self.isc]; nn=int((c==self.A).sum()); c=c[c<self.A]
        obs=np.bincount(c,minlength=self.A); exp=self.p*max(len(c),1)
        chi=float((((obs-exp)**2)/exp).sum())
        return l,nn,chi,len(y)
    def score(self,key):
        l,nn,chi,n=self.parts(key); return l+NULLCOST*nn-LAM*chi
    def render(self,key):
        out=[]
        for it in self.items:
            if it[0]=='c':
                v=key[self.sidx[it[1]]]; out.append(self.M.alpha[v] if v<self.A else '_')
            else: out.append(it[1].upper())
        return ''.join(out)
def anneal(S_,iters,rnd,T0,T1=0.7,init=None):
    A=S_.A; n=len(S_.syms)
    key=np.array([rnd.randrange(A) for _ in range(n)]) if init is None else init.copy()
    cur=S_.score(key); best=cur; bestkey=key.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        if rnd.random()<0.8:
            s=rnd.randrange(n); old=key[s]; new=rnd.randrange(A+1)
            if new==old: continue
            key[s]=new; sc=S_.score(key)
            if sc>cur or rnd.random()<math.exp((sc-cur)/T):
                cur=sc
                if cur>best: best=cur; bestkey=key.copy()
            else: key[s]=old
        else:
            s=rnd.randrange(n); t=rnd.randrange(n)
            if key[s]==key[t]: continue
            key[s],key[t]=key[t],key[s]; sc=S_.score(key)
            if sc>cur or rnd.random()<math.exp((sc-cur)/T):
                cur=sc
                if cur>best: best=cur; bestkey=key.copy()
            else: key[s],key[t]=key[t],key[s]
    return best,bestkey
if __name__=='__main__':
    path=sys.argv[1]; restarts=int(sys.argv[2]); iters=int(sys.argv[3]); seed=int(sys.argv[4]); T0=float(sys.argv[5]) if len(sys.argv)>5 else 10
    M=lm.load(MODEL,order=5,spaces=False); S_=S(load(path),M)
    print('signs',len(S_.syms),'cipher tokens',int(S_.isc.sum()),'freq e',round(float(S_.p[M.index['e']]),3),flush=True)
    rnd=random.Random(seed)
    for r in range(restarts):
        b,k=anneal(S_,iters,rnd,T0); l,nn,chi,n=S_.parts(k)
        print(f'restart {r}: total {b:.1f} lm/char {l/n:.3f} nulls {nn} chi {chi:.0f}\n   '+S_.render(k)+'\n   '+' '.join(f'{s}={M.alpha[k[S_.sidx[s]]] if k[S_.sidx[s]]<M.A else "_"}' for s in S_.syms),flush=True)
