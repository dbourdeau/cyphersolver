"""Likelihood annealer: log P(cipher) = LM(plain) + sum n_s log(n_s/n_value), nulls at a fixed rate, compared with the
key-less unigram model of the signs (gain > 0 = the key explains the text). Values: letters, doubles, and with syl=1 the
commonest bigrams and short words. python solve4.py LM.npy TOK restarts iters fix= merge= syl=0/1 vp=<nats per non-letter value>"""
import sys,re,collections
import numpy as np, numba as nb
AL='abcdefghilmnopqrstuz^'; IX={c:i for i,c in enumerate(AL)}; A=len(AL)
a=[x for x in sys.argv[1:] if '=' not in x]; o=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x)
VAL=list(AL[:-1])+['_']+['bb','cc','dd','ff','gg','ll','mm','nn','pp','rr','ss','tt','zz']
if o.get('syl','0')=='1':
    VAL+=[c+v for c in 'bcdfglmnprstu' for v in 'aeiou']+['che','chi','per','pro','non','con','del','la','et','est','qu','que','quel','questo','vostra','st','nt','nd','er','re','an','en','in','on','al','el','il','ar','or','es','is','sa','signore','signoria','duca','conte']
VAL=list(dict.fromkeys(v.replace('v','u') for v in VAL)); VI={v:i for i,v in enumerate(VAL)}; NV=len(VAL); NUL=VI['_']
ML=max(len(v) for v in VAL); VT=np.full((NV,ML),-1)
for i,v in enumerate(VAL):
    if v!='_':
        for j,c in enumerate(v): VT[i,j]=IX[c]
lp=np.load(a[0]).astype(np.float64); R=int(a[2]); IT=int(a[3])
mg=dict(m.split('>') for m in o.get('merge','').split(',') if m)
runs=[]
for l in open(a[1],encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    for p in re.split(r'\[[^\]]*\]',l):
        t=[mg.get(x,x) for x in p.split() if x!='.']
        if t: runs.append(t)
signs=sorted({s for r in runs for s in r}); si={s:i for i,s in enumerate(signs)}; S=len(signs)
seq=[]
for r in runs: seq+=[-1]+[si[s] for s in r]
seq+=[-1]; seq=np.array(seq); cnt=np.array([(seq==i).sum() for i in range(S)],float); N=cnt.sum(); base=(cnt*np.log(cnt/N)).sum()
fixed=np.full(S,-1)
for kv in o.get('fix','').split(','):
    if ':' in kv:
        g,c=kv.rsplit(':',1)
        if g in si: fixed[si[g]]=VI[c]
prior=np.array([0. if len(v)==1 else (0.5 if len(v)==2 and v[0]==v[1] else float(o.get('vp',3))) for v in VAL]); prior[NUL]=0.5
NP=float(o.get('nullp',-2.5))
@nb.njit
def score(key,seq,lp,A,VT,NV,NUL,cnt,prior,NP):
    s=0.0; E=A-1; mod=A**4; full=0
    for _ in range(4): full=full*A+E
    ctx=full; ML=VT.shape[1]
    for x in seq:
        if x<0: s+=lp[(ctx%mod)*A+E]; ctx=full; continue
        v=key[x]
        if v==NUL: s+=NP; continue
        for j in range(ML):
            if VT[v,j]<0: break
            ctx=(ctx%mod)*A+VT[v,j]; s+=lp[ctx]
    ob=np.zeros(NV)
    for i in range(len(key)): ob[key[i]]+=cnt[i]
    for i in range(len(key)): s+=cnt[i]*np.log(cnt[i]/ob[key[i]])-prior[key[i]]
    return s
@nb.njit
def anneal(seed,IT,seq,lp,A,VT,NV,NUL,cnt,prior,NP,fixed,T0,T1):
    np.random.seed(seed); S=len(fixed); key=np.zeros(S,np.int64)
    for i in range(S): key[i]=fixed[i] if fixed[i]>=0 else np.random.randint(20)
    free=np.array([i for i in range(S) if fixed[i]<0]); cur=score(key,seq,lp,A,VT,NV,NUL,cnt,prior,NP); best=cur; bk=key.copy()
    for it in range(IT):
        T=T0*(T1/T0)**(it/IT); i=free[np.random.randint(len(free))]; oi=key[i]; j=-1; oj=0
        if np.random.random()<0.7: key[i]=np.random.randint(21) if np.random.random()<0.6 else np.random.randint(NV)
        else:
            j=free[np.random.randint(len(free))]; oj=key[j]; key[i]=oj; key[j]=oi
        s=score(key,seq,lp,A,VT,NV,NUL,cnt,prior,NP)
        if s>=cur or np.random.random()<np.exp((s-cur)/T):
            cur=s
            if s>best: best=s; bk=key.copy()
        else:
            if j>=0: key[j]=oj
            key[i]=oi
    return best,bk
@nb.njit(parallel=True)
def many(R,seed,IT,seq,lp,A,VT,NV,NUL,cnt,prior,NP,fixed,T0,T1):
    sc=np.zeros(R); ks=np.zeros((R,len(fixed)),np.int64)
    for r in nb.prange(R):
        b,k=anneal(seed*1000+r,IT,seq,lp,A,VT,NV,NUL,cnt,prior,NP,fixed,T0,T1); sc[r]=b; ks[r]=k
    return sc,ks
sc,ks=many(R,int(o.get('seed',1)),IT,seq,lp,A,VT,NV,NUL,cnt,prior,NP,fixed,float(o.get('t0',6)),float(o.get('t1',0.6)))
od=np.argsort(-sc); show=lambda k:' | '.join(''.join(VAL[k[si[x]]] for x in r) for r in runs)
print('gain over key-less model: %.1f nats (%.3f/sign); next restarts %s'%(sc[od[0]]-base,(sc[od[0]]-base)/N,[round(x-base,1) for x in sc[od[1:6]]]))
for z in od[:int(o.get('top',1))]: print(show(ks[z]))
if o.get('cons'): print(' '.join('%s(%d)=%s'%(signs[i],cnt[i],','.join('%s%d'%(VAL[v],c) for v,c in collections.Counter(ks[od[:8],i]).most_common(3))) for i in np.argsort(-cnt)))
