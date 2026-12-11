import sys,time,pickle
from core import *
def pipeline(exclude=(),iters=4,verbose=True):
    Ls=[load(x) for x in LET if x not in exclude]
    seed=seedkey(exclude); K=seed
    for it in range(iters):
        t=time.time(); tot=0
        for o in Ls: tot+=align(o,K)
        # rebuild K
        K=collections.defaultdict(lambda: collections.defaultdict(float))
        for c,d in seed.items():
            for v,w in d.items(): K[c][v]+=w*(0.67 if it>=1 else 1)
        npin=0
        for o in Ls:
            for i,c,s,lb,rb,m,pin in occs(o):
                v=s.replace(' ','')
                if pin: K[c][v]+=1.0 if m else 0.6; npin+=1
        if verbose: print('iter',it,'score %.0f'%tot,'pinned',npin,'matched',sum(r[2] for o in Ls for r in o.res),'groups',sum(len(o.G) for o in Ls),'%.0fs'%(time.time()-t),flush=True)
    return Ls,K,seed
if __name__=='__main__':
    ex=tuple(sys.argv[2:]) ; Ls,K,seed=pipeline(ex)
    pickle.dump(([(o.name,o.G,occs(o),o.W) for o in Ls],{c:dict(d) for c,d in seed.items()}),open(sys.argv[1],'wb'))
