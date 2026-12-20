# Test: are H1 and H2 two order-preserving numberings of the same (alphabetical) vocabulary?
# Weighted longest-common-subsequence between the frequent groups of H1 (sorted numerically) and of H2
# (sorted numerically, all cyclic rotations), weight = frequency similarity.  Null: H2 numbers shuffled among H2 types.
from corp import *
import numpy as np, random, sys
def prof(h,minf):
    c=counter(h); tot=sum(c.values())
    return sorted((int(g),1000*n/tot) for g,n in c.items() if n>=minf)
def wmat(A,B):
    fa=np.array([f for _,f in A])[:,None]; fb=np.array([f for _,f in B])[None,:]
    r=np.minimum(fa,fb)/np.maximum(fa,fb)
    return np.where(r>=0.6,np.sqrt(np.minimum(fa,fb)),0.0)     # only similar frequencies may be matched
def lcs(W):
    n,m=W.shape; D=np.zeros((n+1,m+1))
    for i in range(1,n+1):
        row=D[i]; prev=D[i-1]
        # D[i][j]=max(prev[j], row[j-1], prev[j-1]+W[i-1][j-1])
        cand=np.maximum(prev[1:],prev[:-1]+W[i-1])
        row[1:]=np.maximum.accumulate(cand)
    return D[n,m]
def best_rot(A,B,W=None):
    W=wmat(A,B) if W is None else W
    m=W.shape[1]; best=(0,0)
    for r in range(0,m,max(1,m//60)):
        s=lcs(np.concatenate([W[:,r:],W[:,:r]],axis=1))
        if s>best[0]: best=(s,r)
    return best
if __name__=='__main__':
    minf=int(sys.argv[1]) if len(sys.argv)>1 else 5
    A=prof('H1',minf); B=prof('H2',minf)
    print('frequent types: H1 %d, H2 %d (min freq %d)'%(len(A),len(B),minf))
    real=best_rot(A,B); print('real best monotone score %.2f (rotation index %d = H2 start %04d)'%(real[0],real[1],B[real[1]][0]))
    realrev=best_rot(A,B[::-1]); print('real, H2 order reversed: %.2f'%realrev[0])
    random.seed(0); null=[]
    for _ in range(40):
        fb=[f for _,f in B]; random.shuffle(fb)
        Bn=[(g,f) for (g,_),f in zip(B,fb)]
        null.append(best_rot(A,Bn)[0])
    null=np.array(null); print('null (frequencies shuffled over the H2 numbers): mean %.2f sd %.2f max %.2f ; z(real)=%.2f  z(rev)=%.2f'%(null.mean(),null.std(),null.max(),(real[0]-null.mean())/null.std(),(realrev[0]-null.mean())/null.std()))
