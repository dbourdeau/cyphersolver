# homophonic SA: each unit -> one letter ; segments scored separately
import sys,random,math
sys.path.insert(0,'/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/courtin-1657/tools')
from common import *
segs=load_segments(sys.argv[1]); seed=int(sys.argv[2]); iters=int(sys.argv[3])
Q,F=quad_model()
units=sorted({t for s in segs for t in s}); idx={u:i for i,u in enumerate(units)}
S=[[idx[t] for t in s] for s in segs]
AL='abcdefghilmnopqrstuxz'
freq={'e':15,'a':8,'s':8,'i':8,'t':7,'n':7,'r':7,'u':7,'l':5,'o':5,'d':4,'c':3,'m':3,'p':3,'q':1,'f':1,'b':1,'g':1,'h':1,'x':.5,'z':.2}
pool=[a for a in freq for _ in range(int(freq[a]*2+1))]
def score(k):
    sc=0
    for s in S:
        p=''.join(k[i] for i in s)
        for j in range(len(p)-3): sc+=Q.get(p[j:j+4],F)
    return sc
best=None
rnd=random.Random(seed)
for r in range(int(sys.argv[4]) if len(sys.argv)>4 else 3):
    k=[rnd.choice(pool) for _ in units]; cur=score(k); T=3.0
    for it in range(iters):
        i=rnd.randrange(len(units)); old=k[i]; k[i]=rnd.choice(AL)
        ns=score(k)
        if ns>=cur or rnd.random()<math.exp((ns-cur)/T): cur=ns
        else: k[i]=old
        T=max(0.05,3.0*(1-it/iters))
    if best is None or cur>best[0]: best=(cur,k[:])
cur,k=best
print(round(cur,1))
for s in segs: print(''.join(k[idx[t]] for t in s))
print(' '.join(f'{u}={k[idx[u]]}' for u in units))
