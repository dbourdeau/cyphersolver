"""Annealer on the run-marked 5-gram model (blm.py). python solve2.py LM.npy TOK restarts iters fix=S:l,.. klw= null= synth=seed"""
import sys,re,collections,random
import numpy as np, numba as nb
AL='abcdefghilmnopqrstuz^'; IX={c:i for i,c in enumerate(AL)}; A=len(AL); K=5; NULL=A
a=[x for x in sys.argv[1:] if '=' not in x]; o=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x)
lp=np.load(a[0]).astype(np.float64); R=int(a[2]); IT=int(a[3])
runs=[]
for l in open(a[1],encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    for p in re.split(r'\[[^\]]*\]',l):
        if o.get('dots','0')=='1': ps=p.split(' . ')
        else: ps=[p]
        for q in ps:
            t=[x for x in q.split() if x!='.']
            if t: runs.append(t)
P=dict(a=11.4,e=11.5,i=9.8,o=9.8,n=7,r=6.6,l=6.2,t=6.0,s=5.3,c=4.4,d=4.0,u=5,m=3,p=3,g=1.7,h=1.3,f=1.1,b=1,q=.6,z=.6)
truth=None
if 'synth' in o:   # same run lengths, real Italian text, random homophonic key with the same number of signs
    rnd=random.Random(int(o['synth'])); txt=open(o['text'],encoding='utf-8',errors='ignore').read().lower()
    w=re.sub('[^a-z ]','',re.sub(r'\s+',' ',txt).replace('v','u').replace('j','i').replace('y','i').replace('k','c').replace('w','u').replace('x','s')).split()
    p=rnd.randrange(len(w)//2,len(w)-3000); nsign=len({s for r in runs for s in r}); hom={c:1 for c in P}
    while sum(hom.values())<nsign:
        c=max(P,key=lambda c:P[c]/hom[c]**1.5*rnd.uniform(.6,1.4)); hom[c]+=1
    new=[]; truth={}
    for r in runs:
        s=''
        while len(s)<len(r): s+=w[p]; p+=1
        p+=3
        t=[]
        for c in s:
            g=c+str(rnd.randrange(hom[c])); truth[g]=c; t.append(g)
        new.append(t)
    runs=new
    if 'nfix' in o:
        L=[g for r in runs for g in r]; f=collections.Counter(L); gs=rnd.sample(sorted(f),int(o['nfix'])); o['fix']=','.join('%s:%s'%(g,truth[g]) for g in gs)
signs=sorted({s for r in runs for s in r}); si={s:i for i,s in enumerate(signs)}; S=len(signs)
seq=[]
for r in runs: seq+=[-1]+[si[s] for s in r]
seq+=[-1]; seq=np.array(seq); cnt=np.array([(seq==i).sum() for i in range(S)],float); N=cnt.sum()
fr=np.full(A,1e-4)
for c,v in P.items(): fr[IX[c]]=v/100
fr/=fr.sum(); letters=np.arange(A-1)
fixed=np.full(S,-1)
for kv in o.get('fix','').split(','):
    if ':' in kv:
        g,c=kv.rsplit(':',1); fixed[si[g]]=NULL if c=='_' else IX[c]
@nb.njit
def score(key,seq,lp,A,cnt,fr,N,klw,npen):
    s=0.0; E=A-1; mod=A**4; ctx=0; nn=0
    for _ in range(4): ctx=ctx*A+E
    for x in seq:
        if x<0: v=E
        else:
            v=key[x]
            if v==A: nn+=1; continue
        ctx=(ctx%mod)*A+v; s+=lp[ctx]
        if x<0:
            ctx=0
            for _ in range(4): ctx=ctx*A+E
    ob=np.zeros(A+1)
    for i in range(len(key)): ob[key[i]]+=cnt[i]
    T=N-nn; kl=0.0
    for j in range(A):
        if ob[j]>0: kl+=ob[j]*np.log(ob[j]/T/fr[j])
    return s-klw*kl-npen*nn
@nb.njit
def anneal(seed,IT,seq,lp,A,cnt,fr,N,klw,npen,fixed,letters,usenull,T0,T1):
    np.random.seed(seed); S=len(fixed); key=np.zeros(S,np.int64)
    for i in range(S): key[i]=fixed[i] if fixed[i]>=0 else letters[np.random.randint(len(letters))]
    free=np.array([i for i in range(S) if fixed[i]<0])
    cur=score(key,seq,lp,A,cnt,fr,N,klw,npen); best=cur; bk=key.copy()
    for it in range(IT):
        T=T0*(T1/T0)**(it/IT)
        i=free[np.random.randint(len(free))]; oi=key[i]; j=-1; oj=0
        if np.random.random()<0.75:
            if usenull and np.random.random()<0.06: key[i]=A
            else: key[i]=letters[np.random.randint(len(letters))]
        else:
            j=free[np.random.randint(len(free))]; oj=key[j]; key[i]=oj; key[j]=oi
        s=score(key,seq,lp,A,cnt,fr,N,klw,npen)
        if s>=cur or np.random.random()<np.exp((s-cur)/T):
            cur=s
            if s>best: best=s; bk=key.copy()
        else:
            if j>=0: key[j]=oj
            key[i]=oi
    return best,bk
@nb.njit(parallel=True)
def many(R,seed,IT,seq,lp,A,cnt,fr,N,klw,npen,fixed,letters,usenull,T0,T1):
    sc=np.zeros(R); ks=np.zeros((R,len(fixed)),np.int64)
    for r in nb.prange(R):
        b,k=anneal(seed*1000+r,IT,seq,lp,A,cnt,fr,N,klw,npen,fixed,letters,usenull,T0,T1); sc[r]=b; ks[r]=k
    return sc,ks
klw=float(o.get('klw',0.5)); npen=float(o.get('null',3.0)); un=o.get('usenull','0')=='1'
sc,ks=many(R,int(o.get('seed',1)),IT,seq,lp,A,cnt,fr,N,klw,npen,fixed,letters,un,float(o.get('t0',6)),float(o.get('t1',0.6)))
al=list(AL)+['_']
def show(k): return ' | '.join(''.join(al[k[si[x]]] for x in r) for r in runs)
od=np.argsort(-sc)
if truth:
    tk=np.array([IX[truth[s]] for s in signs]); print('truth',round(score(tk,seq,lp,A,cnt,fr,N,klw,npen),1),show(tk))
    for z in od[:5]: print(round(sc[z],1),'acc %.2f'%(cnt[(ks[z]==tk)].sum()/N))
seen=set()
for z in od:
    t=show(ks[z])
    if t in seen: continue
    seen.add(t); print(round(sc[z],1),t,'\n')
    if len(seen)>=int(o.get('top',3)): break
top=od[:max(8,R//10)]
print('consensus (top %d):'%len(top),' '.join('%s(%d)=%s'%(signs[i],cnt[i],','.join('%s%d'%(al[v],c) for v,c in collections.Counter(ks[top,i]).most_common(3))) for i in np.argsort(-cnt)))
