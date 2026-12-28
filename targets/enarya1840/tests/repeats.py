"""Repeated sign groups that both readers saw, against shuffles and against real Oromo with the same reading error.
Run from this folder:  echo real | python repeats.py ;  echo "syl 0.15" | python repeats.py ;  echo "let 0.25" | python repeats.py
The Oromo sample is not kept here: put about 30,000 letters of any Oromo prose in oromo_sample.txt (five articles of om.wikipedia.org were used)."""
import numpy as np,random,re,sys,contextlib,io
import re,random,collections,numpy as np,sys
from lab import load,test,stats,shuf
t=re.sub(r'[^a-z ]',' ',open('oromo_sample.txt',encoding='utf8').read().lower().replace("'",''))
C=['ch','dh','ny','ph','sh','ts']
def syl(w):
    o=[];i=0
    while i<len(w):
        c=w[i:i+2] if w[i:i+2] in C else w[i]
        if c in 'aeiou':
            if o and o[-1]==c+'_v': pass
            o.append(c);i+=1
            while i<len(w) and w[i]==c: i+=1
            continue
        i+=len(c)
        if i<len(w) and w[i:i+len(c)]==c: i+=len(c)   # gemination not written
        if i<len(w) and w[i] in 'aeiou':
            v=w[i];i+=1
            while i<len(w) and w[i]==v: i+=1
            o.append(c+v)
        else: o.append(c)
    return o
S=[s for w in t.split() for s in syl(w)];A=[c for w in t.split() for c in w]
lens=[len(l) for l in load('../signs_reader2.tsv')]
def run(src,ntypes,e,rng):
    n=sum(lens);k=rng.randrange(len(src)-n);x=src[k:k+n]
    ty=sorted(set(x));m={};rng.shuffle(ty)
    for i,y in enumerate(ty): m[y]=i%ntypes
    x=[m[y] for y in x];pool=x[:];x=[rng.choice(pool) if rng.random()<e else y for y in x];it=iter(x)
    return [[next(it) for _ in range(l)] for l in lens]

def m(f): return {r.split('\t')[0]:'+'.join(p.split('/')[0] for p in r.rstrip('\n').split('\t')[1].split('+')) for r in open(f,encoding='utf8') if '\t' in r}
A_=m('../signs_reader1.tsv');B_=m('../signs_reader2.tsv');K=[k for k in A_ if A_[k]!='?' and B_.get(k)!='?' and not(A_[k]=='O' and B_[k]=='O')]
ln=np.array([int(k.split('.')[0]) for k in K]);n=len(K)
cod=lambda x:np.unique(np.array(x),return_inverse=True)[1]
ok={k:np.array([ln[i]==ln[i+k-1] for i in range(n-k+1)]) for k in (2,3,4)}
def cnt(a,b,mode):
    Ea=a[:,None]==a[None];Eb=b[:,None]==b[None];E=Ea&Eb if mode=='and' else (Ea|Eb)
    r={'dbl':int((np.diag(E,1)&ok[2]).sum())}
    for k in (2,3,4):
        T=np.ones((n-k+1,n-k+1),bool)
        for j in range(k): T&=E[j:n-k+1+j,j:n-k+1+j]
        T&=ok[k][:,None]&ok[k][None];r[k]=int(np.triu(T,k).sum())
    return r
def z(a,b,mode,rng,N=100):
    x=cnt(a,b,mode);Z=[]
    for _ in range(N): p=rng.permutation(n);Z.append(cnt(a[p],b[p],mode))
    return {k:(x[k],round(np.mean([q[k] for q in Z]),1),round((x[k]-np.mean([q[k] for q in Z]))/(np.std([q[k] for q in Z])+.05),1)) for k in x}
rg=np.random.default_rng(2)
a,b=cod([A_[k] for k in K]),cod([B_[k] for k in K])
def agr(a,b):
    Ea=np.triu(a[:,None]==a[None],1);Eb=np.triu(b[:,None]==b[None],1);return round((Ea&Eb).sum()/Ea.sum(),2),round((Ea&Eb).sum()/Eb.sum(),2)
REAL={'dbl':0,2:0,3:3,4:0}
REAL=cnt(a,b,'and')
part=sys.stdin.read().strip()
if part=='real':
    print('n',n,'agreement',agr(a,b))
    for md in ('and','or'): print('REAL',md,z(a,b,md,rg,150))
    f=[(i,j) for i in range(n-2) for j in range(i+3,n-2) if ok[3][i] and ok[3][j] and all(a[i+q]==a[j+q] and b[i+q]==b[j+q] for q in range(3))]
    for i,j in f: print(K[i],K[j],[A_[K[i+q]]+'|'+B_[K[i+q]] for q in range(3)])
else:
    nm,e=part.split();e=float(e);sr,nt=(S,57) if nm=='syl' else (A,33);rng=random.Random(7);out=[];ag=[]
    for _ in range(20):
        k=rng.randrange(len(sr)-n);x=sr[k:k+n];ty=sorted(set(x));rng.shuffle(ty);mm={y:i%nt for i,y in enumerate(ty)};x=[mm[y] for y in x]
        q=[[rng.choice(x) if rng.random()<e else y for y in x] for _ in (0,1)];q[0]=[y%33 for y in q[0]];aa,bb=cod(q[0]),cod(q[1]);ag.append(agr(aa,bb));out.append(z(aa,bb,'and',rg,10))
    print(nm,e,'agreement',np.round(np.mean(ag,0),2),{k:('obs',round(np.mean([o[k][0] for o in out]),1),'chance',round(np.mean([o[k][1] for o in out]),1),'range',min(o[k][0] for o in out),max(o[k][0] for o in out),'n<=real',sum(o[k][0]<=REAL[k] for o in out)) for k in out[0]})
