import re,math,random,json,sys,collections
import numpy as np
A='абвгґдеєжзиіїйклмнопрстуфхцчшщюяь^'
N=len(A)-1; ix={c:i for i,c in enumerate(A)}
C=collections.Counter()
for l in open('../ur/avr.jsonl',encoding='utf8'):
    j=json.loads(l); t=(j['NAME'] or '')+' '+(j['STEXT'] or '')+' '+' '.join(x or '' for x in (j.get('DA_APERS_NAME') or []))
    for w in re.findall(r"[А-ЯҐЄІЇ][а-яґєії]{2,}",t):
        w=w.lower()
        if all(c in ix for c in w): C[w]+=1
T=np.full((N+1,)*3,0.0)
for w,k in C.items():
    s='^^'+w+'^'
    for a,b,c in zip(s,s[1:],s[2:]): T[ix[a],ix[b],ix[c]]+=1+math.log(k)
B=T.sum(0); U=B.sum(0); u=(U+1)/(U.sum()+N+1)
bi=(B+15*u)/(B.sum(1,keepdims=True)+15)
P=np.log((T+8*bi[None])/(T.sum(2,keepdims=True)+8))
W=[l.split() for l in open('rolls.txt')]
S=sorted({x for w in W for x in w}); si={s:i for i,s in enumerate(S)}; n=len(S)
F={'1/7':'к','1/4':'и','1/6':'ь','1/10':'ь','6/4':'с','4/9':None}
cnt=collections.Counter(x for w in W for x in w)
print(n,sum(cnt.values()))
if len(sys.argv)>1 and sys.argv[1]=='ctl':
    q=[x for w in W for x in w]; random.Random(1).shuffle(q); it=iter(q); W=[[next(it) for _ in w] for w in W]
WW=[[N,N]+[si[x] for x in w]+[-1] for w in W]
occ=[[k for k,w in enumerate(W) if s in w] for s in S]
fixed={si['1/7']:'к'} if len(sys.argv)<3 else {}
def ws(k,wi):
    s=0; a=b=N
    for x in WW[wi][2:]:
        c=k[x] if x>=0 else N
        s+=PL[a][b][c]; a,b=b,c
    return s
PL=P.tolist()
def run(seed,I=1500000):
    r=random.Random(seed); uf=[math.exp(math.log(v)) for v in u[:N]]
    k=[r.choices(range(N),uf)[0] for _ in S]
    for i,c in fixed.items(): k[i]=ix[c]
    sc=[ws(k,i) for i in range(len(W))]; tot=sum(sc); T0=5
    wt=[1+len(o)**.5 for o in occ]
    pick=r.choices(range(n),wt,k=I)
    for it in range(I):
        t=T0*(1-it/I)**1.5+.15; i=pick[it]
        if i in fixed: continue
        o=k[i]; k[i]=r.randrange(N); ns=[ws(k,w) for w in occ[i]]; d=sum(ns)-sum(sc[w] for w in occ[i])
        if d>0 or r.random()<math.exp(d/t):
            for w,v in zip(occ[i],ns): sc[w]=v
            tot+=d
        else: k[i]=o
    return tot,k
from multiprocessing import Pool
if __name__=='__main__':
    with Pool(3) as p: R=sorted(p.map(run,range(9)),key=lambda x:-x[0])
    for t,k in R: print(round(t),' '.join(''.join(A[k[si[x]]] for x in w) for w in W[:22]))
    k=R[0][1]
    print(' '.join(f"{s}={A[k[si[s]]]}" for s in sorted(S,key=lambda s:tuple(map(int,s.split('/'))))))
    for w in W: print(' '.join(w),'|',''.join(A[k[si[x]]] for x in w))
    json.dump({s:A[k[si[s]]] for s in S},open('keyctl.json','w'),ensure_ascii=False)
