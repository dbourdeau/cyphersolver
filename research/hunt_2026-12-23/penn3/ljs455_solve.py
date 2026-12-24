"""Solving attempt on LJS 455 ff. 60v-61r with controls. python ljs455_solve.py [restarts]
Homophonic hill climb with annealing: every sign class -> one Arabic letter, letters may repeat (penalised towards recipe letter frequencies).
Model: ar-mamluk order 4 without spaces, mixed with a 3-gram model of the clear recipes round the cipher (training folios only)."""
import sys,io,contextlib,math
from pathlib import Path
from collections import Counter
import numpy as np
H=Path(__file__).resolve().parent; sys.path[:0]=[str(H),str(H.parents[2])]; sys.stdout.reconfigure(encoding='utf8')
from lang import lm
with contextlib.redirect_stdout(io.StringIO()): import ljs455_compare as c
base=lm.load('ar-mamluk',order=4,spaces=False); A=len(base.alpha); alpha=base.alpha
secs={};k=None
for l in open(H/'ljs455_clear_recipes.txt',encoding='utf8'):
    if l.startswith('#'): k='control' if '(control' in l else 'train'; continue
    secs[k]=secs.get(k,'')+' '+l.strip()
enc=lambda s: base.encode(lm.norm(s,'arabic').replace(' ',''))
train,ctrl=enc(secs['train']),enc(secs['control'])
r=lm.DenseLM.build(''.join(alpha[i] for i in train),3,alpha)
rl=np.exp(r.lp.reshape(A,A,A)); T=np.log(.6*np.exp(base.lp.reshape((A,)*4))+.4*rl[None]+1e-7)
freq=(np.bincount(train,minlength=A)+.5); freq/=freq.sum()
W=.7                                      # weight of the letter-frequency penalty
def total(x,starts):                      # x letters; windows inside runs only
    w=np.array([x[i:i+4] for i in starts]); return T[w[:,0],w[:,1],w[:,2],w[:,3]].sum()
def solve(runs,restarts,seed,iters=14000):
    rng=np.random.default_rng(seed); flat=sum(runs,[]); sy=sorted(set(flat)); ix={s:i for i,s in enumerate(sy)}
    s=np.array([ix[t] for t in flat]); n=len(s); cnt=np.bincount(s,minlength=len(sy))
    st=[];p=0
    for q in runs: st+=range(p,p+len(q)-3); p+=len(q)
    w=s[np.array(st)[:,None]+np.arange(4)]
    touch=[np.where((w==i).any(1))[0] for i in range(len(sy))]
    def sc(key,rows=None):
        v=key[w if rows is None else w[rows]]; return T[v[:,0],v[:,1],v[:,2],v[:,3]].sum()
    def pen(key):
        o=np.bincount(key,weights=cnt,minlength=A)/n; nz=o>0; return W*n*(o[nz]*np.log(o[nz]/freq[nz])).sum()
    best=(-1e9,None)
    for _ in range(restarts):
        key=rng.choice(A,len(sy),p=freq); P=pen(key); cur=sc(key)-P
        for it in range(iters):
            t=6*(1-it/iters)+.25; k2=key.copy(); i=rng.integers(len(sy))
            if rng.random()<.5: k2[i]=rng.integers(A); rows=touch[i]
            else:
                j=rng.integers(len(sy)); k2[i],k2[j]=key[j],key[i]; rows=np.union1d(touch[i],touch[j])
            P2=pen(k2); d=sc(k2,rows)-sc(key,rows)-P2+P if len(rows) else P-P2
            if d>0 or rng.random()<math.exp(d/t): key,P=k2,P2; cur+=d
            if cur>best[0]: best=(cur,key.copy())
    key=best[1]; return best[0]/n,sc(key)/len(st),[''.join(alpha[key[ix[t]]] for t in q) for q in runs]
def shuffled(runs,seed):
    f=sum(runs,[]); np.random.default_rng(seed).shuffle(f); o=[];p=0
    for q in runs: o.append(f[p:p+len(q)]);p+=len(q)
    return o
def control(runs,seed,err=0.):              # recipe text, same run lengths, about as many signs: letters get 1-2 homophones
    rng=np.random.default_rng(seed); n=sum(map(len,runs)); K=len(set(sum(runs,[]))); a=rng.integers(0,len(ctrl)-n); pt=list(ctrl[a:a+n])
    let=[l for l,_ in Counter(pt).most_common()]; h={l:[l*10] for l in let}
    for l in let[:max(0,K-len(let))]: h[l].append(l*10+1)
    ct=[int(rng.choice(h[l])) for l in pt]; al=sorted(set(ct)); ct=[int(rng.choice(al)) if rng.random()<err else x for x in ct]
    o=[];q=[];p=0
    for u in runs: o.append(ct[p:p+len(u)]);q.append(''.join(alpha[l] for l in pt[p:p+len(u)]));p+=len(u)
    return o,q
if __name__=='__main__':
    R=int(sys.argv[1]) if len(sys.argv)>1 else 6
    full=[c.norm(c.b[k],c.B1) for k in sorted(c.b)]
    variants={'all signs':full,'alif null':[[x for x in q if x!='A'] for q in full]}
    u=[]
    for q in full:
        i=0;o=[]
        while i<len(q):
            if q[i]=='A' and i+1<len(q) and q[i+1]=='H': o.append('AH');i+=2
            else: o.append(q[i]);i+=1
        u.append(o)
    variants['alif+hah one sign']=u
    variants['first copy, all signs']=[c.norm(c.a[k],c.A1) for k in sorted(c.b)]
    variants['all signs, reversed runs']=[q[::-1] for q in full]
    for name,runs in variants.items():
        n=sum(map(len,runs)); print(f'\n== {name}: {n} signs, {len(set(sum(runs,[])))} classes',flush=True)
        g,p,out=solve(runs,R,1); print(f'text      obj {g:.3f} lm {p:.3f}'); print(' / '.join(out),flush=True)
        s=[solve(shuffled(runs,i),R,i)[:2] for i in range(5)]; print('shuffled  obj',' '.join(f'{x[0]:.3f}' for x in s),'lm',' '.join(f'{x[1]:.3f}' for x in s),flush=True)
        if name.startswith(('all signs','alif null')) and 'rev' not in name:
            for err in (0,.06,.15):
                res=[]
                for i in range(4):
                    ct,pt=control(runs,i,err); x=solve(ct,R,i); acc=np.mean([a==b for a,b in zip(''.join(x[2]),''.join(pt))]); res.append(f'{x[0]:.3f}/{x[1]:.3f}/{acc:.0%}')
                print(f'control err {err:.0%} obj/lm/letters right:',' '.join(res),flush=True)
