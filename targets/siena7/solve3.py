"""Annealer with the structure of the Sienese keys of the 1450s (research/siena2308/keys): several signs per vowel, one per
consonant, single signs for doubled letters, nulls. python solve3.py LM.npy TOK restarts iters fix=S:val,.. lam=6 null=3 dbl=2"""
import sys,re,collections
import numpy as np, numba as nb
AL='abcdefghilmnopqrstuz^'; IX={c:i for i,c in enumerate(AL)}; A=len(AL)
VAL=list(AL[:-1])+['bb','cc','dd','ff','gg','ll','mm','nn','pp','rr','ss','tt','zz','_']; VI={v:i for i,v in enumerate(VAL)}; NV=len(VAL)
V1=np.array([IX[v[0]] if v!='_' else -1 for v in VAL]); V2=np.array([IX[v[1]] if len(v)==2 else -1 for v in VAL])
a=[x for x in sys.argv[1:] if '=' not in x]; o=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x)
lp=np.load(a[0]).astype(np.float64); R=int(a[2]); IT=int(a[3])
merge=dict(m.split('>') for m in o.get('merge','').split(',') if m)
runs=[]
for l in open(a[1],encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    for p in re.split(r'\[[^\]]*\]',l):
        for q in (p.split(' . ') if o.get('dots','0')=='1' else [p]):
            t=[]
            for x in q.split():
                if x!='.': t+=merge.get(x,x).split('+') if merge.get(x,x)!='+' else ['+']
            if t: runs.append(t)
signs=sorted({s for r in runs for s in r}); si={s:i for i,s in enumerate(signs)}; S=len(signs)
seq=[]
for r in runs: seq+=[-1]+[si[s] for s in r]
seq+=[-1]; seq=np.array(seq); cnt=np.array([(seq==i).sum() for i in range(S)],float); N=cnt.sum()
fixed=np.full(S,-1)
for kv in o.get('fix','').split(','):
    if ':' in kv:
        g,c=kv.rsplit(':',1)
        if g in si: fixed[si[g]]=VI[c]
P=dict(a=11.4,e=11.5,i=9.8,o=9.8,n=7,r=6.6,l=6.2,t=6.0,s=5.3,c=4.4,d=4.0,u=5,m=3,p=3,g=1.7,h=1.3,f=1.1,b=1,q=.6,z=.6)
fr=np.full(A,1e-4)
for c,v in P.items(): fr[IX[c]]=v/100
fr/=fr.sum()
VOW=np.array([v in 'aeiou' for v in VAL]); 
@nb.njit
def score(key,seq,lp,A,V1,V2,VOW,NV,cnt,lam,npen,dbl,fr,klw):
    s=0.0; E=A-1; mod=A**4; full=0
    for _ in range(4): full=full*A+E
    ctx=full
    for x in seq:
        if x<0:
            s+=lp[(ctx%mod)*A+E]; ctx=full; continue
        v=key[x]
        if v==NV-1: s-=npen; continue
        ctx=(ctx%mod)*A+V1[v]; s+=lp[ctx]
        if V2[v]>=0:
            ctx=(ctx%mod)*A+V2[v]; s+=lp[ctx]
    use=np.zeros(NV); ob=np.zeros(A); T=0.0
    for i in range(len(key)):
        v=key[i]
        if v<NV-1:
            ob[V1[v]]+=cnt[i]; T+=cnt[i]
            if V2[v]>=0: ob[V2[v]]+=cnt[i]; T+=cnt[i]
    for j in range(A):
        if ob[j]>0: s-=klw*ob[j]*np.log(ob[j]/T/fr[j])
    for i in range(len(key)): use[key[i]]+=1
    for v in range(NV-1):
        if VOW[v]: s-=1.0*max(0,use[v]-6)
        elif use[v]>1: s-=lam*(use[v]-1)
        if v>=20: s-=dbl*use[v]
    return s
@nb.njit
def anneal(seed,IT,seq,lp,A,V1,V2,VOW,NV,cnt,lam,npen,dbl,fr,klw,fixed,T0,T1):
    np.random.seed(seed); S=len(fixed); key=np.zeros(S,np.int64); vw=np.array([0,4,8,12,18])
    for i in range(S): key[i]=fixed[i] if fixed[i]>=0 else np.random.randint(NV)
    free=np.array([i for i in range(S) if fixed[i]<0])
    cur=score(key,seq,lp,A,V1,V2,VOW,NV,cnt,lam,npen,dbl,fr,klw); best=cur; bk=key.copy()
    for it in range(IT):
        T=T0*(T1/T0)**(it/IT)
        i=free[np.random.randint(len(free))]; oi=key[i]; j=-1; oj=0
        if np.random.random()<0.6:
            u=np.random.random()
            if u<0.45: key[i]=vw[np.random.randint(5)]
            elif u<0.5: key[i]=NV-1
            else: key[i]=np.random.randint(NV)
        else:
            j=free[np.random.randint(len(free))]; oj=key[j]; key[i]=oj; key[j]=oi
        s=score(key,seq,lp,A,V1,V2,VOW,NV,cnt,lam,npen,dbl,fr,klw)
        if s>=cur or np.random.random()<np.exp((s-cur)/T):
            cur=s
            if s>best: best=s; bk=key.copy()
        else:
            if j>=0: key[j]=oj
            key[i]=oi
    return best,bk
@nb.njit(parallel=True)
def many(R,seed,IT,seq,lp,A,V1,V2,VOW,NV,cnt,lam,npen,dbl,fr,klw,fixed,T0,T1):
    sc=np.zeros(R); ks=np.zeros((R,len(fixed)),np.int64)
    for r in nb.prange(R):
        b,k=anneal(seed*1000+r,IT,seq,lp,A,V1,V2,VOW,NV,cnt,lam,npen,dbl,fr,klw,fixed,T0,T1); sc[r]=b; ks[r]=k
    return sc,ks
sc,ks=many(R,int(o.get('seed',1)),IT,seq,lp,A,V1,V2,VOW,NV,cnt,float(o.get('lam',6)),float(o.get('null',3.0)),float(o.get('dbl',1.0)),fr,float(o.get('klw',0.7)),fixed,float(o.get('t0',6)),float(o.get('t1',0.6)))
def show(k): return ' | '.join(''.join(VAL[k[si[x]]] for x in r) for r in runs)
od=np.argsort(-sc); seen=set()
for z in od:
    t=show(ks[z])
    if t in seen: continue
    seen.add(t); print(round(sc[z],1),t,'\n')
    if len(seen)>=int(o.get('top',3)): break
top=od[:max(8,R//10)]
print('consensus (top %d):'%len(top),' '.join('%s(%d)=%s'%(signs[i],cnt[i],','.join('%s%d'%(VAL[v],c) for v,c in collections.Counter(ks[top,i]).most_common(3))) for i in np.argsort(-cnt)))
