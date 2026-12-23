# scores only windows whose three pairs are all known; used for heads/tails and gaps
from test import *
def kmean(z):
    ok=(z[:-2]<100)&(z[1:-1]<100)&(z[2:]<100)
    if ok.sum()<8:
        ok2=(z[:-1]<100)&(z[1:]<100)
        if ok2.sum()<8: return None
        return table[100,z[:-1][ok2],z[1:][ok2]].mean()
    return table[z[:-2],z[1:-1],z[2:]][ok].mean()
def bestk(a,sizes,codes=None):
    r=(-9,)
    for c in codes or O:
        for n in sizes:
            if n%2: continue
            b=a[:n] if len(a)>=n else np.r_[a,-np.ones(n-len(a),int)]
            m=kmean(dinomes(b,c,n))
            if m is not None and m>r[0]: r=(m,c,n)
    return r
def run(name,g,seqf,sizes,N=499,seed=5):
    a=arr(seqf(g)); s=sizes(len(a)) if callable(sizes) else sizes
    R=bestk(a,s); rng=random.Random(seed); mx=[bestk(arr(seqf(shuf(g,rng))),s)[0] for _ in range(N)]
    n=R[2]; b=a[:n] if len(a)>=n else np.r_[a,-np.ones(n-len(a),int)]
    z=dinomes(b,R[1],n)
    print(f'{name}: best {R[0]:.3f} order {R[1]} size {n}; shuffles max {max(mx):.3f} mean {np.mean(mx):.3f} (n={N}); known pairs {(z<100).sum()}/{len(z)} ||',text(z,KEY),flush=True)
D=norm(); full=lambda n:[n-f for f in range(5)]
if __name__=='__main__':
    for k in ('45154','15514','3871','23b','12789','3774s','25394','1903s','67208','2205','77','207','67280','116','641s'):
        run(k,D[k][0],seq,full)
    # 369: head only, late groups not present; size from the indicator
    hs=lambda g:''.join((x[:2]+x[3:] if i<10 else x) for i,x in enumerate(g[1:]))
    run('369',D['369'][0],hs,range(880,910,2)); run('154',D['154'][0],hs,range(460,476,2))
