import sys; sys.argv=['x']
exec(open('sol.py').read().split("from multiprocessing")[0])
K0=json.load(open('key.json'))
FX={'1/7':'к','4/2':'і','10/2':'і','12/2':'е','8/4':'о','11/3':'а','2/5':'л','7/3':'с','5/4':'л','1/1':'в','12/3':'л','9/6':'н','6/4':'с','5/1':'ш','2/1':'г','8/2':'е','3/10':'в','10/6':'м'}
fixed={si[a]:c for a,c in FX.items()}
best=None
for seed in range(4):
    r=random.Random(seed); k=[ix[FX.get(s,K0[s])] for s in S]; sc=[ws(k,i) for i in range(len(W))]; tot=sum(sc)
    for it in range(250000):
        t=1.5*(1-it/250000)+.1; i=r.randrange(n)
        if i in fixed: continue
        o=k[i]; k[i]=r.randrange(N); ns=[ws(k,w) for w in occ[i]]; d=sum(ns)-sum(sc[w] for w in occ[i])
        if d>0 or r.random()<math.exp(d/t):
            for w,v in zip(occ[i],ns): sc[w]=v
            tot+=d
        else: k[i]=o
    if best is None or tot>best[0]: best=(tot,k[:])
print(best[0]); k=best[1]
print(' '.join(f"{s}={A[k[si[s]]]}" for s in sorted(S,key=lambda s:tuple(map(int,s.split('/'))))))
print(' '.join(''.join(A[k[si[x]]] for x in w) for w in W))
