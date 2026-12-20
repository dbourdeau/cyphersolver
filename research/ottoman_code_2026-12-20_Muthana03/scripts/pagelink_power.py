# Power check for pagelink.py: split H1 by telegram into two halves, relabel one half with a synthetic
# page shift + per-page line shift, and see whether the detector recovers the page shift.
from corp import *
import numpy as np, random, collections
from pagelink import xcorr
def M(cnt,conv='first'):
    m=np.zeros((100,100))
    for g,n in cnt.items():
        p,l=(int(g[:2]),int(g[2:])) if conv=='first' else (int(g[2:]),int(g[:2]))
        m[p,l]+=n
    return np.log1p(m)
def detect(A,B):
    X=xcorr(A,B)
    na=np.linalg.norm(A,axis=1)[:,None,None]+1e-9; nb=np.linalg.norm(B,axis=1)[None,:,None]+1e-9
    Z=(X/(na*nb)).max(axis=2)
    sc=np.array([sum(Z[a,(a+c)%100] for a in range(100)) for c in range(100)])
    return sc.argmax(),(sc.max()-sc.mean())/sc.std()
random.seed(5)
for trial in range(5):
    ks=list(H['H1']); random.shuffle(ks)
    a=collections.Counter(g for k in ks[:len(ks)//2] for g in H['H1'][k])
    b=collections.Counter(g for k in ks[len(ks)//2:] for g in H['H1'][k])
    c=random.randrange(100); sh=[random.randrange(100) for _ in range(100)]
    b2=collections.Counter()
    for g,n in b.items():
        p,l=int(g[:2]),int(g[2:]); b2['%02d%02d'%((p+c)%100,(l+sh[p])%100)]+=n
    print('trial',trial,'true page shift',c,'detected (c,z):',detect(M(a),M(b2)),' tokens',sum(a.values()),sum(b.values()))
