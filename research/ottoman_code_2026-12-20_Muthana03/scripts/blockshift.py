# Piecewise test: does a block of ~100 consecutive H1 numbers map onto a block of consecutive H2 numbers
# with the order kept (H2 = H1 + d for a block-specific d, in ordinary arithmetic, either direction)?
from corp import *
import numpy as np, random, collections
def vec(c):
    v=np.zeros(10000)
    for g,n in c.items(): v[int(g)]=np.log1p(n)
    return v
def scan(a,b,width=100,step=50):
    out=[]
    Bf=np.fft.rfft(b)
    for s in range(0,10000,step):
        w=np.zeros(10000); idx=np.arange(s,s+width)%10000; w[idx]=a[idx]
        if (w>0).sum()<6: continue
        X=np.fft.irfft(np.conj(np.fft.rfft(w))*Bf,n=10000)
        z=(X-X.mean())/X.std()
        out.append((z.max(),s,int(z.argmax())))
    return out
def summary(name,a,b):
    for rev in (False,True):
        bb=b[::-1].copy() if rev else b
        o=scan(a,bb)
        zs=np.array([x[0] for x in o])
        print('%-28s %s windows %d  mean best-z %.2f  max %.2f  #z>8: %d'%(name,'rev' if rev else 'fwd',len(o),zs.mean(),zs.max(),(zs>8).sum()), [x for x in sorted(o,reverse=True)[:3]])
if __name__=='__main__':
    c1,c2=counter('H1'),counter('H2')
    summary('REAL H1->H2',vec(c1),vec(c2))
    rng=np.random.default_rng(0)
    summary('NULL (H2 scrambled)',vec(c1),rng.permutation(vec(c2)))
    # positive control: H1-1915 vs H1-later with block shifts (blocks of 100, random offsets)
    e=collections.Counter(g for k,gs in H['H1'].items() if T[k]['date']<'1916' for g in gs)
    l=collections.Counter(g for k,gs in H['H1'].items() if T[k]['date']>='1916' for g in gs)
    random.seed(4); offs=[random.randrange(10000) for _ in range(100)]
    l2=collections.Counter()
    for g,n in l.items(): l2['%04d'%((int(g)+offs[int(g)//100])%10000)]+=n
    summary('POSITIVE CONTROL (block shifts)',vec(e),vec(l2))
