"""Homophonic substitution annealer (Latin, no word breaks). Clear words in [..] are kept as fixed plaintext context.
usage: hom.py <stream file> [restarts] [iters] [seed] [model]
stream: whitespace tokens; cipher words are strings of sign characters; '|' unknown break; '[word]' clear word."""
import sys, os, math, random, re
import numpy as np
REPO=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','..'))
sys.path.insert(0, REPO)
from lang import lm

def load_stream(path):
    """returns list of items: ('c', sign) or ('p', letter) or ('|',)"""
    items=[]
    raw=open(path,encoding='utf8').read()
    for tok in re.findall(r'\[[^\]]*\]|\S+', raw):
        if tok.startswith('['):
            for ch in lm.norm(tok[1:-1],'latin',spaces=False): items.append(('p',ch))
        elif tok=='|': items.append(('|',))
        else:
            for ch in tok: items.append(('c',ch))
    return items

def prepare(items, M):
    syms=sorted({it[1] for it in items if it[0]=='c'})
    sidx={s:i for i,s in enumerate(syms)}
    A=M.A
    # sequence array: value >=0 -> sign index ; fixed plaintext stored separately
    segs=[]; cur=[]
    for it in items:
        if it[0]=='|':
            if cur: segs.append(cur); cur=[]
        else: cur.append(it)
    if cur: segs.append(cur)
    return syms,sidx,segs

class Scorer:
    def __init__(self, segs, sidx, M):
        self.M=M; k=M.order; A=M.A
        # concatenate segments with bookkeeping of valid n-gram windows
        sign=[];fixed=[];valid=[]
        for seg in segs:
            start=len(sign)
            for it in seg:
                if it[0]=='c': sign.append(sidx[it[1]]); fixed.append(-1)
                else: sign.append(-1); fixed.append(M.index[it[1]])
            for i in range(start, len(sign)-k+1): valid.append(i)
        self.sign=np.array(sign); self.fixed=np.array(fixed); self.valid=np.array(valid)
        self.iscipher=self.sign>=0
        self.k=k; self.A=A; self.n=len(valid)
        self.ncipher=int(self.iscipher.sum())
        corp=lm.norm(open(REPO+'/lang/corpora/la-gutenberg.txt',encoding='utf8',errors='ignore').read()[:3000000],'latin',spaces=False)
        e=np.bincount(M.encode(corp),minlength=A).astype(float)+1; self.exp=e/e.sum()*self.ncipher
        self.lam=float(os.environ.get('LAM','0.6'))
    def plain(self,key):
        x=self.fixed.copy(); x[self.iscipher]=key[self.sign[self.iscipher]]; return x
    def score(self,key):
        x=self.plain(key); ctx=np.zeros(len(self.valid),dtype=np.int64)
        for j in range(self.k): ctx=ctx*self.A+x[self.valid+j]
        obs=np.bincount(x[self.iscipher],minlength=self.A)
        chi=float((((obs-self.exp)**2)/self.exp).sum())
        return float(self.M.lp[ctx].sum())-self.lam*chi
    def lmscore(self,key):
        x=self.plain(key); ctx=np.zeros(len(self.valid),dtype=np.int64)
        for j in range(self.k): ctx=ctx*self.A+x[self.valid+j]
        return float(self.M.lp[ctx].sum())

def anneal(S, nsym, M, iters, rnd, T0=12.0, T1=1.0, init=None, counts=None):
    A=M.A
    key=np.array([rnd.randrange(A) for _ in range(nsym)]) if init is None else init.copy()
    cur=S.score(key); best=cur; bestkey=key.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        if rnd.random()<0.8:
            s=rnd.randrange(nsym); old=key[s]; new=rnd.randrange(A)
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

def render(items,key,sidx,M):
    out=[]
    for it in items:
        if it[0]=='c': out.append(M.alpha[key[sidx[it[1]]]])
        elif it[0]=='p': out.append(it[1].upper())
        else: out.append(' | ')
    return ''.join(out)

if __name__=='__main__':
    path=sys.argv[1]; restarts=int(sys.argv[2]) if len(sys.argv)>2 else 8; iters=int(sys.argv[3]) if len(sys.argv)>3 else 200000
    seed=int(sys.argv[4]) if len(sys.argv)>4 else 1; model=sys.argv[5] if len(sys.argv)>5 else 'la'
    M=lm.load(model,order=5,spaces=False)
    items=load_stream(path); syms,sidx,segs=prepare(items,M); S=Scorer(segs,sidx,M)
    print('signs',len(syms),'cipher letters',S.ncipher,'windows',S.n,flush=True)
    rnd=random.Random(seed); allbest=(-1e18,None)
    for r in range(restarts):
        b,k=anneal(S,len(syms),M,iters,rnd)
        print(f'restart {r}: {b/S.n:.3f} lm {S.lmscore(k)/S.n:.3f}  '+render(items,k,sidx,M)[:150],flush=True)
        if b>allbest[0]: allbest=(b,k)
    b,k=allbest
    print('BEST per-window %.3f lm-only %.3f'%(b/S.n,S.lmscore(k)/S.n)); print('key:',' '.join(f'{s}={M.alpha[k[sidx[s]]]}' for s in syms)); print(render(items,k,sidx,M))
