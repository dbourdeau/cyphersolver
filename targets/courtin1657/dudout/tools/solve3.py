# SA with fixed multi-letter units; free units -> single letters
import sys,random,math,collections,json
sys.path.insert(0,'/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/courtin-1657/tools')
from common import *
segs=load_segments(sys.argv[1]); fixed=json.load(open(sys.argv[2])); seed=int(sys.argv[3]); iters=int(sys.argv[4]); W=float(sys.argv[5])
Q,F=quad_model()
txt=norm(open(CORPUS,encoding='utf8',errors='replace').read()); c=collections.Counter(txt); tot=sum(c.values())
uni={a:c[a]/tot for a in c if c[a]/tot>0.0005}; AL=sorted(uni)
units=sorted({t for s in segs for t in s}); free=[u for u in units if u not in fixed]
rnd=random.Random(seed)
cnt=collections.Counter(t for s in segs for t in s)
def score(k):
    sc=0
    for s in segs:
        p=''.join(k[t] for t in s)
        for j in range(len(p)-3): sc+=Q.get(p[j:j+4],F)
    lc=collections.Counter()
    for u in free: lc[k[u]]+=cnt[u]
    n=sum(cnt[u] for u in free)
    chi=sum((lc[a]-n*uni[a])**2/(n*uni[a]) for a in AL)
    return sc-W*chi
best=None
for r in range(2):
    k=dict(fixed)
    for u in free: k[u]=rnd.choices(AL,[uni[a] for a in AL])[0]
    cur=score(k)
    for it in range(iters):
        u=rnd.choice(free); old=k[u]; k[u]=rnd.choice(AL); ns=score(k); T=3*(1-it/iters)+0.02
        if ns>=cur or rnd.random()<math.exp((ns-cur)/T): cur=ns
        else: k[u]=old
    if best is None or cur>best[0]: best=(cur,dict(k))
cur,k=best; print(round(cur,1))
for i,s in enumerate(segs): print(f'S{i+1:02d}',' '.join(k[t] if t in fixed else k[t].upper() for t in s))
print(json.dumps({u:k[u] for u in free}))
