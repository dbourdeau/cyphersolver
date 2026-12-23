import orders, sys, re, random, numpy as np, math
from orders import O, M
from lit import T
from lit2 import T2
T.update(T2)
def run(s,L,o,rng,it=4000):
    w=len(o);q,r=divmod(L,w);ln=[q+(c<r) for c in o]; pos={c:i for i,c in enumerate(o)}
    base=np.cumsum([0]+ln[:-1]); pad=np.concatenate([np.full(60,26),s,np.full(400,26)]); H=q+1
    pairs=[(pos[c],pos[c+1],0) for c in range(w-1)]+[(pos[w-1],pos[0],1)]
    col=lambda i,d: np.concatenate([pad[60+base[i]+d:60+base[i]+d+ln[i]],np.full(H-ln[i],26)])
    ps=lambda p,cs: M[cs[p[0]][:H-1],cs[p[1]][1:]].sum() if p[2] else M[cs[p[0]],cs[p[1]]].sum()
    d=np.zeros(w,int); cs=[col(i,0) for i in range(w)]; cur=sum(ps(p,cs) for p in pairs); best=(cur,d.copy())
    for k in range(it):
        i=rng.randrange(w); step=rng.choice([-5,-2,-1,1,2,5]); nd=d.copy()
        if rng.random()<.5: nd[i:]+=step
        else: nd[i]+=step
        if abs(nd).max()>45 or np.abs(np.diff(nd)).max()>10: continue
        nc=[col(j,nd[j]) for j in range(w)]
        new=sum(ps(p,nc) for p in pairs); pen=0.8*(np.count_nonzero(np.diff(nd))-np.count_nonzero(np.diff(d)))
        Tm=3*(1-k/it)+.2
        if new-cur-pen>0 or rng.random()<math.exp((new-cur-pen)/Tm):
            d,cs,cur=nd,nc,new
            if cur>best[0]: best=(cur,d.copy())
    d=best[1]; cs=[col(j,d[j]) for j in range(w)]
    ch='abcdefghijklmnopqrstuvwxyz.'
    return best[0],''.join(ch[cs[pos[c]][i]] for i in range(H) for c in range(w))
n,k=sys.argv[1],sys.argv[2]
L=[L for (m,L) in T if m==n][0]
s=np.array([ord(c)-97 if c.isalpha() else 26 for c in re.sub(r'\s','',T[(n,L)])])
b=max((run(s,L,O[k],random.Random(i)) for i in range(3)))
print(n,round(b[0],1)); print(b[1])
