import sys,json,re,random,itertools
import numpy as np
T='C:/Users/dbour/cypher-hunt500b/targets/'
sys.path.insert(0,'sw'); from norm import norm
sys.path.insert(0,T+'swet1921')
import indicators as I
KEY=I.KEY; table=I.score_table()
O={}
for c,o in I.BANK.items(): O[c]=o
for n,w in I.WIRES.items():
    for p in('','B_'):
        if p+'order' in w: O.setdefault(w.get(p+'code',n)+('' if tuple(O.get(w.get(p+'code',n),w[p+'order']))==tuple(w[p+'order']) else '/'+n),w[p+'order'])
for l in open(T+'swet1921_latin/orders.tsv').read().splitlines()[1:]:
    c,o=l.split('\t'); o=list(map(int,o.split()))
    if o not in O.values(): O[c+'L']=o
uniq={}
for c,o in O.items(): uniq.setdefault(tuple(o),c)
O={c:list(o) for o,c in uniq.items()}
LK={l.split('\t')[0]:l.split('\t')[1] for l in open(T+'swet1921_latin/key.tsv',encoding='utf8').read().splitlines()[1:]}
def seq(g):
    b=g[1:]; return ''.join((x[:2]+x[3:] if i<10 else x) for i,x in enumerate(b) if i not in(len(b)-3,len(b)-2))
from functools import lru_cache
@lru_cache(None)
def pos(c,size):
    o=O[c];w=len(o); return np.array([i for col in o for i in range(col,size,w)])
def arr(s): return np.array([int(x) if x.isdigit() else -1 for x in s])
def dinomes(a,c,size):
    r=np.empty(size,int); r[pos(c,size)]=a[:size]; x,y=r[::2],r[1::2]
    return np.where((x<0)|(y<0),100,10*x+y)
def mean(z):
    z=np.r_[100,100,z]; return table[z[:-2],z[1:-1],z[2:]].mean(dtype='f8')
def best(a,codes=None,fills=range(5)):
    r=(-9,)
    for c in codes or O:
        for f in fills:
            n=len(a)-f
            if n%2 or n<20: continue
            m=mean(dinomes(a,c,n))
            if m>r[0]: r=(m,c,f)
    return r
def shuf(g,rng):
    h=list(g); ids=[i for i in range(1,len(g)-1) if g[i]!='?????']; v=[g[i] for i in ids]; rng.shuffle(v)
    for i,x in zip(ids,v): h[i]=x
    return h
def gapped(g,gaps):
    G=[g]
    for q in gaps:
        if q[0]=='head': continue
        a,b,d=q; N=[]
        for h in G:
            if 0<d<=12: N+= [h[:p]+['?????']*d+h[p:] for p in range(a,b-d+1)]
            elif d==-1: N+=[h[:p]+h[p+1:] for p in range(a,b+1)]
            else: N.append(h)
        G=N
    return G
def text(z,K): return ''.join(K.get(f'{v:02d}','?') if v<100 else '·' for v in z)
if __name__=='__main__':
    rng=random.Random(11); print(len(O),'orders'); out={}
    for k,(g,gap,_) in norm().items():
        G=gapped(g,gap); R=(-9,)
        for h in G:
            a=arr(seq(h)); r=best(a)
            if r[0]>R[0]: R=r+(h,)
        N=60 if len(G)>1 else 199
        mx=[]
        for _ in range(N):
            s=shuf(g,rng); H=gapped(s,gap); mx.append(max(best(arr(seq(h)))[0] for h in (H if len(H)<30 else H[::8])))
        z=dinomes(arr(seq(R[3])),R[1],len(seq(R[3]))-R[2])
        print(f'{k:7} best {R[0]:.3f} order {R[1]} fill {R[2]} | shuffles max {max(mx):.3f} mean {np.mean(mx):.3f} n={N}  ||',text(z,KEY)[:150],flush=True)
