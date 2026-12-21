# Test: H1 and H2 number the same book (page label shift c, per-page line shift s).
from corp import *
import numpy as np
def mat(h,conv,w='log'):
    M=np.zeros((100,100))
    for g,n in counter(h).items():
        p,l=(int(g[2:]),int(g[:2])) if conv=='last' else (int(g[:2]),int(g[2:]))
        M[p,l]+=n
    return np.log1p(M) if w=='log' else M
def xcorr(A,B):
    # X[a,b,s] = sum_l A[a,l]*B[b,(l+s)%100]
    Af=np.fft.rfft(A,axis=1); Bf=np.fft.rfft(B,axis=1)
    return np.fft.irfft(np.conj(Af)[:,None,:]*Bf[None,:,:],n=100,axis=2)
if __name__=='__main__':
    for c1 in ('first','last'):
        for c2 in ('first','last'):
            for rev in (False,True):
                A=mat('H1',c1); B=mat('H2',c2)
                if rev: B=B[:,::-1]
                X=xcorr(A,B)
                na=np.linalg.norm(A,axis=1)[:,None,None]+1e-9; nb=np.linalg.norm(B,axis=1)[None,:,None]+1e-9
                Z=(X/(na*nb)).max(axis=2)   # best line shift for each page pair
                sc=np.array([sum(Z[a,(a+c)%100] for a in range(100)) for c in range(100)])
                sc2=np.array([sum(Z[a,(c-a)%100] for a in range(100)) for c in range(100)])
                z=lambda s:(s.max()-s.mean())/s.std()
                print(c1,c2,'rev' if rev else 'fwd','page b=a+c: best c=%d z=%.2f | b=c-a: best c=%d z=%.2f | global max Z %.3f, mean rowmax %.3f'%(sc.argmax(),z(sc),sc2.argmax(),z(sc2),Z.max(),Z.max(axis=1).mean()))
