# Faster anneal: rescore only runs containing the changed sign. Usage: solve2.py seed iters [--anch] [--tgt-only]
import sys, random, json, collections
import numpy as np
sys.path.insert(0,'C:/Users/dbour/cypher/targets/gonzaga1439/work')
import solve as S
args=sys.argv
seed=int(args[1]); iters=int(args[2])
rng=random.Random(seed)
R=[r for r in (S.tgt if '--tgt-only' in args else S.allr) if len(r)>1]
cnt=collections.Counter(x for r in R for x in r)
signs=[s for s,_ in cnt.most_common()]
L=S.L
fixed=set(S.anch) if '--anch' in args else set()
occ=collections.defaultdict(set)
for i,r in enumerate(R):
    for x in r: occ[x].add(i)
key={s:(S.anch[s] if s in fixed else rng.choice('eaoinrltsc')) for s in signs}
def sr(i): return S.M.score(''.join(key[x] for x in R[i]))
rs=[sr(i) for i in range(len(R))]; cur=sum(rs); best=(cur,dict(key))
free=[s for s in signs if s not in fixed]
T=6.0
for it in range(iters):
    s=rng.choice(free); old=key[s]; new=rng.choice(L)
    if new==old: continue
    key[s]=new; idx=occ[s]; ns={i:sr(i) for i in idx}
    d=sum(ns[i]-rs[i] for i in idx)
    if d>0 or rng.random()<np.exp(d/T):
        for i in idx: rs[i]=ns[i]
        cur+=d
        if cur>best[0]: best=(cur,dict(key))
    else: key[s]=old
    T=max(0.2,T*(1-6.0/iters))
key=best[1]; n=sum(len(r) for r in R)
print('seed',seed,'score/char %.3f'%(best[0]/n))
print(json.dumps({s:key[s] for s in signs if cnt[s]>=3}))
for r in S.tgt: print(''.join(key.get(x,'?') for x in r))
