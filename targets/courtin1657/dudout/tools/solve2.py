# homophonic SA with unigram chi2 penalty; units -> letters; segments separate
import sys,random,math,collections
sys.path.insert(0,'/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/courtin-1657/tools')
from common import *
def run(segs,seed,iters,W=0.3,restarts=2,fixed=None,Q=None,F=None,uni=None):
    units=sorted({t for s in segs for t in s}); idx={u:i for i,u in enumerate(units)}
    S=[[idx[t] for t in s] for s in segs]; n=sum(len(s) for s in S)
    AL=sorted(uni); rnd=random.Random(seed)
    cnt=collections.Counter(t for s in S for t in s)
    def score(k):
        sc=0; lc=collections.Counter()
        for s in S:
            p=''.join(k[i] for i in s)
            for j in range(len(p)-3): sc+=Q.get(p[j:j+4],F)
        for i,c in cnt.items(): lc[k[i]]+=c
        chi=sum((lc[a]-n*uni[a])**2/(n*uni[a]) for a in AL)
        return sc-W*chi
    best=None
    for r in range(restarts):
        k=[rnd.choices(AL,[uni[a] for a in AL])[0] for _ in units]
        if fixed:
            for u,v in fixed.items():
                if u in idx: k[idx[u]]=v
        cur=score(k); T0=4.0
        for it in range(iters):
            i=rnd.randrange(len(units))
            if fixed and units[i] in fixed: continue
            old=k[i]; k[i]=rnd.choice(AL); ns=score(k)
            T=T0*(1-it/iters)+0.02
            if ns>=cur or rnd.random()<math.exp((ns-cur)/T): cur=ns
            else: k[i]=old
        if best is None or cur>best[0]: best=(cur,k[:])
    cur,k=best
    return cur,{u:k[idx[u]] for u in units}
if __name__=='__main__':
    segs=load_segments(sys.argv[1]); Q,F=quad_model()
    txt=norm(open(CORPUS,encoding='utf8',errors='replace').read()); c=collections.Counter(txt); tot=sum(c.values())
    uni={a:c[a]/tot for a in c if c[a]/tot>0.0005}
    sc,key=run(segs,int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),Q=Q,F=F,uni=uni)
    print(round(sc,1))
    for s in segs: print(''.join(key[t] for t in s))
    print(' '.join(f'{u}={v}' for u,v in sorted(key.items())))
