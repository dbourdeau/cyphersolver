"""Solving attempt on the sign lines of cpp 10a 215 with controls. python cpp215_solve.py [restarts]
Sign class -> letter by annealing (letters may repeat, penalised towards the language's letter frequencies)."""
import sys,math
from pathlib import Path
from collections import Counter
import numpy as np
H=Path(__file__).resolve().parent; sys.path.insert(0,'C:/Users/dbour/cypher');  # main checkout, read only: it holds the cached Latin model
import socket
def _no(*a,**k): raise RuntimeError('network refused')
socket.socket.connect=_no; socket.create_connection=_no; socket.getaddrinfo=_no; sys.stdout.reconfigure(encoding='utf8')
from lang import lm
R=int(sys.argv[1]) if len(sys.argv)>1 else 4
L=[l.split()[1:] for l in open(H/'cpp215_signs.txt',encoding='utf8') if l.strip() and l[0]!='#']
S=set('123yjY')
def units(q):
    o=[]
    for t in q:
        if t in S and o and not o[-1].endswith(')'): o[-1]+='('+t+')'
        else: o.append(t if t not in S else '('+t+')')
    return o
V={'every sign':L,'strokes dropped':[[t for t in q if t not in S] for q in L],'sign+strokes one unit':[units(q) for q in L],'dots ignored, strokes dropped':[[t.strip("'-") for t in q if t not in S] for q in L]}
def solve(M,A,freq,runs,R,seed,iters=12000):
    rng=np.random.default_rng(seed); f=sum(runs,[]); sy=sorted(set(f)); ix={s:i for i,s in enumerate(sy)}; s=np.array([ix[t] for t in f]); n=len(s); cnt=np.bincount(s)
    st=[];p=0
    for q in runs: st+=range(p,p+len(q)-3); p+=len(q)
    w=s[np.array(st)[:,None]+np.arange(4)]
    def sc(k):
        v=k[w]; o=np.bincount(k,weights=cnt,minlength=A)/n; z=o>0
        return M[v[:,0],v[:,1],v[:,2],v[:,3]].sum()-.7*n*(o[z]*np.log(o[z]/freq[z])).sum()
    best=(-1e9,None)
    for _ in range(R):
        k=rng.choice(A,len(sy),p=freq); cur=sc(k)
        for it in range(iters):
            t=6*(1-it/iters)+.25; k2=k.copy(); i=rng.integers(len(sy))
            if rng.random()<.5: k2[i]=rng.integers(A)
            else: j=rng.integers(len(sy)); k2[i],k2[j]=k[j],k[i]
            c=sc(k2)
            if c>cur or rng.random()<math.exp((c-cur)/t): k,cur=k2,c
            if cur>best[0]: best=(cur,k.copy())
    return best[0]/n,[[int(best[1][ix[t]]) for t in q] for q in runs]
def cut(f,runs):
    o=[];p=0
    for q in runs: o.append(list(f[p:p+len(q)]));p+=len(q)
    return o
for name in sys.argv[2:] or ('la-letters',):
    m=lm.load(name,order=4,spaces=False); al=m.alpha; A=len(al); M=m.lp.reshape((A,)*4); P=np.exp(M)
    # letter shares and control text: sampled from the model itself, so the control has no unseen source text
    rng=np.random.default_rng(0); x=[0,1,2]
    for _ in range(6000):
        p=P[x[-3],x[-2],x[-1]]; x.append(int(rng.choice(A,p=p/p.sum())))
    x=x[500:]; freq=(np.bincount(x,minlength=A)+.5); freq/=freq.sum()
    for vn,runs in V.items():
        n=sum(map(len,runs)); K=len(set(sum(runs,[]))); g,o=solve(M,A,freq,runs,R,1)
        print(f'\n== {name} | {vn}: {n} units, {K} classes\ntext {g:.3f}',' / '.join(''.join(al[i] for i in q) for q in o),flush=True)
        r=[]
        for i in range(4):
            f=sum(runs,[]); np.random.default_rng(i).shuffle(f); r.append('%.3f'%solve(M,A,freq,cut(f,runs),R,i)[0])
        print('shuffled',*r,flush=True)
        for err in (0,.1):
            r=[]
            for i in range(3):
                g2=np.random.default_rng(i); a=g2.integers(0,len(x)-n); pt=x[a:a+n]; c=Counter(pt).most_common(); h={l:[(l,0)] for l,_ in c}
                for l,_ in c[:max(0,K-len(c))]: h[l].append((l,1))
                ct=[h[l][g2.integers(len(h[l]))] for l in pt]; sy=sorted(set(ct)); ct=[sy[g2.integers(len(sy))] if g2.random()<err else t for t in ct]
                g3,o=solve(M,A,freq,cut([str(t) for t in ct],runs),R,i); r.append('%.3f/%.0f%%'%(g3,100*np.mean([a==b for a,b in zip(sum(o,[]),pt)])))
            print(f'control, misread {err:.0%}: obj/letters right',*r,flush=True)
