"""Directional tests, preserving exactly each row's observed counts unless indicated."""
from data import *
from math import comb, factorial
from fractions import Fraction
from itertools import combinations, permutations,product
def exact_dots():
    # The nonoverlapping triples of the same outline following a different outline.
    blocks=[];summary=[]
    for i,r in enumerate(P):
        for j in range(len(r)-3):
            s=list(map(shape,r[j:j+4]))
            if len(set(s[1:]))==1 and s[0]!=s[1]:
                summary.append([i+1,j+1,fmt(r[j:j+4])])
                if r[j]==34 and s[1]==6:blocks.append((i,j+1))
    # Enumerate assignments of dots to identical outlines in each affected row.
    per=[]
    for i in sorted(set(i for i,j in blocks)):
        positions=[j for j,t in enumerate(P[i]) if shape(t)==6]
        orders=sorted(set(permutations(P[i][j] for j in positions)))
        per.append([[tuple(a[positions.index(j):positions.index(j)+3]) for k,j in blocks if k==i] for a in orders])
    ways=Counter()
    for opts in product(*per):
        z=flat(opts)
        if all(sorted(t)==[7,7,27] for t in z):
            ways['same_composition']+=1
            if len(set(z))==3:ways['three_offsets']+=1
            if [x[0].index(27) for x in opts]==[0,1,2]:ways['firsts_in_order']+=1
        ways['total']+=1
    # Conditional on the fixed 4 blocks, under a global permutation of shape 7 points.
    globalp=Fraction(3**4*comb(35,21)*comb(14,7),comb(47,29)*comb(18,7))
    return dict(blocks=summary,per_line=ways,global_same=float(globalp),
                six_in_row5=float(Fraction(comb(8,6),comb(9,6))))
def sim(t,seed=787,N=50000):
    # Scan over ALL symbols for the maximum number of disjoint runs (length >=3)
    # following an identical exact token. Independently permute tokens within each row.
    rng=np.random.default_rng(seed);v=np.array(flat(t),int)
    r=np.repeat(np.arange(len(t)),list(map(len,t)))
    sh=np.array(list(map(shape,v)));dt=np.array(list(map(dot,v)))
    ia=np.flatnonzero(r[:-1]==r[1:]); ib=ia+1
    ia2=np.flatnonzero(r[:-2]==r[2:]);ia3=np.flatnonzero(r[:-3]==r[3:])
    ia5=np.flatnonzero(r[:-5]==r[5:])
    starts=np.cumsum([0]+[len(a)for a in t[:-1]])
    groups=[np.flatnonzero(r==i)for i in range(len(t))]
    L=np.tile(np.arange(len(v)),(500,1))
    results=[]
    for n in range(N//len(L)):
        for b in groups:L[:,b]=b[np.argsort(rng.random((len(L),len(b))),axis=1)]
        m=np.r_[np.arange(len(v))[None,:],L] if n==0 else L
        a=sh[m];b=dt[m];u=v[m]
        def hits(arr,ix,k):return np.logical_and.reduce([arr[:,ix]==arr[:,ix+j] for j in range(1,k)])
        # Pairs in both phases. Number of repeated pair collisions.
        def collisions(j):
            g=np.concatenate([q[j:-1:2]for q in groups])
            pairs=u[:,g]*55+u[:,g+1]
            off=3025*np.arange(len(m))[:,None]
            freq=np.bincount((pairs+off).ravel(),minlength=len(m)*3025).reshape(len(m),-1)
            return (freq*(freq-1)//2).sum(1)
        # windows differing from the anchor outline and containing >=3 identical outlines
        ok=(a[:,ia3]!=a[:,ia3+1])&hits(a,ia3+1,3)
        idx=55*13*np.arange(len(m))[:,None]+13*u[:,ia3]+a[:,ia3+1]
        maxblock=np.bincount(idx[ok],minlength=55*13*len(m)).reshape(len(m),-1).max(1)
        results.append(np.stack([maxblock,hits(a,ia2,3).sum(1),hits(u,ia5,6).sum(1),
            (b[:,ia]==b[:,ib]).sum(1), (b[:,ia2]==b[:,ia2+2]).sum(1),
            (b[:,(starts[:,None]+np.arange(4)).ravel()]==2).sum(1),
            collisions(0),collisions(1)],axis=1))
    a=np.concatenate(results);a=np.c_[a,np.abs(a[:,6]-a[:,7])]
    return {k:dict(value=z[0],mean=z[1:].mean(),lo=int(np.count_nonzero(z[1:]<=z[0])),hi=int(np.count_nonzero(z[1:]>=z[0])),n=N)
            for k,z in zip('same_anchor_shape triple_outline run6 near_dots lag2_dots two_first4 pairs0 pairs1 abs_diff'.split(),a.T)}
def odd():
    # conditional on a total of 257 and 9 positive lengths; sensitivity to assumed minimum
    def conditional(minimum):
        m=minimum+(1-minimum%2)
        return comb((257-9*m)//2+8,8)/comb(257-9*minimum+8,8)
    return {str(k):conditional(k)for k in (1,15,20,21,23)}
def code_pairs(t):
    out={}
    for mode in [lambda x:x,shape,dot]:
        for off in [0,1]:
            xy=[(mode(a),mode(b)) for z in t for a,b in zip(z[off::2],z[off+1::2])]
            f=Counter(xy)
            out[mode.__name__+str(off)]=dict(total=len(xy),vocab=len(f),once=sum(x==1 for x in f.values()),top=f.most_common(5))
    return out
def gap_data(x):
    delta=[np.diff(a) for a in x]
    d=[v/np.median(v) for v in delta]
    anc=anchors(P)
    def by(i):
        y=d[i];j=anc[i]
        return dict(first3=np.mean(y[:3]),rest=np.mean(y[3:]),gap4=y[3],pair_delta=np.mean(y[::2])-np.mean(y[1::2]),
                    central=y[j-1:j+2].tolist() if j else None)
    a=[by(i) for i in range(9)]
    # For each line, compare with every circular offset of its row of center distances.
    def rotate(fn,idx=range(9),twoside=False):
        vals=[np.array([fn(i,np.roll(d[i],j)) for j in range(len(d[i]))]) for i in idx]
        obs=np.mean([v[0] for v in vals]);rng=np.random.default_rng(248)
        dist=np.mean([rng.choice(v,100000)for v in vals],0)
        if twoside:dist=np.abs(dist)
        return dict(observed=obs,mean=dist.mean(),tail=int((dist>=(abs(obs)if twoside else obs)-1e-10).sum()),n=len(dist))
    return dict(lines=a,first3=rotate(lambda i,y:y[:3].mean()-y[3:].mean()),
        fourth=rotate(lambda i,y:y[3]-np.mean(np.delete(y,3))),
        parity=rotate(lambda i,y:y[::2].mean()-y[1::2].mean(),twoside=True),
        flanks=rotate(lambda i,y:(y[anc[i]-1]+y[anc[i]+1])/2-y[anc[i]],train),
        within=rotate(lambda i,y:y[anc[i]]-y.mean(),train))
def indep(t):
    # Conditional randomization test for dots vs outlines, preserving both margins by row.
    v=flat(t);s=np.array(list(map(shape,v)));d=np.array(list(map(dot,v)))
    r=np.repeat(np.arange(len(t)),list(map(len,t)))
    groups=[np.flatnonzero(r==i)for i in range(len(t))]
    rng=np.random.default_rng(452)
    f=np.bincount(s,minlength=13)[:,None]*np.bincount(d)/len(d)
    f[f==0]=1
    a=[]
    for i in range(50):
        b=np.tile(d,(1000,1))
        for g in groups:b[:,g]=d[g][rng.random((len(b),len(g))).argsort(axis=1)]
        if i==0:b=np.r_[d[None,:],b]
        h=np.bincount((np.arange(len(b))[:,None]*39+3*s+b).ravel(),minlength=len(b)*39).reshape(-1,13,3)
        a.extend((((h-f)**2/f).sum((1,2))).tolist())
    return dict(chi2=a[0],tail=sum(v>=a[0] for v in a[1:]),n=len(a)-1)
if __name__=='__main__':
    out=dict(dots=exact_dots(),odd=odd(),pairs=code_pairs(P),gaps=gap_data(X),independence=indep(P),
        all=sim(P),training=sim(rows(P,train)),start_dots=[[dot(v) for v in r[:4]]for r in P])
    dump('motifs.json',out)
    print(out['dots'],out['odd'],out['pairs'],out['gaps'],out['independence'],out['all'],out['training'])
