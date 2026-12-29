# joint method with annealing and restarts; scoring on the graphics card
from gpu import *
def decode(ads,known,clear,LAM=.7,sweeps=7,restarts=4,seed=0,rep=3.,cpen=2.,mx=10,blocks=4,allow=None):
    rng=random.Random(seed);gen=torch.Generator().manual_seed(seed);occ=collections.defaultdict(list)
    for a,x in enumerate(ads):
        for i,w in enumerate(x):
            if known.get(w,w) is None:occ[w].append((a,i))
    pen=torch.zeros(len(CAND))
    for w in clear:
        if w in IX:pen[IX[w]]-=cpen
    votes=collections.defaultdict(list)
    for r in range(restarts):
        H={}
        for s in range(sweeps):
            last=s>=sweeps-2;T=0 if last else 2.5*(1-s/(sweeps-2));th=0 if last else [4,3,2,1,.5,0,0][min(s,6)]
            ws=list(occ);rng.shuffle(ws)
            for bl in range(blocks):
                bw=ws[bl::blocks];Q=[];R=[]
                for w in bw:
                    oc=occ[w] if len(occ[w])<=mx else rng.sample(occ[w],mx);a0=len(Q)
                    for a,i in oc:
                        Q.append(enc([None if y==w else (y if y not in known else known[y] if known[y] is not None else H.get(y,(None,))[0]) for y in ads[a]]+['.'],i))
                    R.append((a0,len(Q)))
                L=scores(Q);tak=collections.defaultdict(float)
                for y,(c,m) in H.items():
                    if y not in bw:tak[c]=max(tak[c],min(rep,m))
                new=[]
                for w,(a0,a1) in zip(bw,R):
                    n=len(occ[w]);sc=L[a0:a1].mean(0)*n-LAM*(n-1)*P0+pen
                    if allow and w in allow:sc=sc+allow[w]
                    for c,m in tak.items():sc[IX[c]]-=m
                    g=-torch.log(-torch.log(torch.rand(len(CAND),generator=gen).clamp(1e-9,1-1e-7)))
                    j=int((sc+T*g).argmax());o=sc.topk(2).values;new.append((w,CAND[j],float(o[0]-o[1])))
                new.sort(key=lambda t:-t[2]);used=set()
                for w,c,m in new:
                    if m>=th and not(c in used and not last):H[w]=(c,m);used.add(c)
                    else:H.pop(w,None)
        for w,(c,m) in H.items():votes[w].append((c,m))
    return votes,{w:len(q) for w,q in occ.items()}
def tally(votes):
    out={}
    for w,v in votes.items():
        c=collections.Counter(x for x,_ in v);mm=collections.defaultdict(list)
        for x,m in v:mm[x].append(m)
        out[w]=[(x,n,sum(mm[x])/n) for x,n in c.most_common()]
    return out
