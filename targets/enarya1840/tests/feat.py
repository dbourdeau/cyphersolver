import numpy as np,json
from PIL import Image
from scipy import ndimage as nd
def norm(m,ctx=28):
    ys,xs=np.nonzero(m);m=m[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(float);h,w=m.shape;s=ctx/max(h,w)
    im=Image.fromarray((m*255).astype('uint8')).resize((max(3,round(w*s)),max(3,round(h*s))),Image.BILINEAR);o=np.zeros((36,36));a=np.array(im)/255.;y=(36-a.shape[0])//2;x=(36-a.shape[1])//2;o[y:y+a.shape[0],x:x+a.shape[1]]=a
    return nd.gaussian_filter(o,1.3)
def sims(F):
    n=len(F);X=np.array(F);best=np.full((n,n),-1.)
    B=X.reshape(n,-1);B=B/np.linalg.norm(B,axis=1,keepdims=True)
    V=[]
    for ang in (-8,0,8):
        R=nd.rotate(X,ang,axes=(1,2),reshape=False,order=1)
        for dy in (-2,0,2):
            for dx in (-2,0,2):
                Y=np.roll(np.roll(R,dy,1),dx,2).reshape(n,-1);Y=Y/np.linalg.norm(Y,axis=1,keepdims=True);best=np.maximum(best,Y@B.T)
    best=np.maximum(best,best.T);np.fill_diagonal(best,0);return best
def runs(S,order,line):
    # order: list of indices in reading order; count n-gram matches within lines
    out={}
    P=S[np.ix_(order,order)];n=len(order);line=np.array(line)
    for k in (2,3):
        ok=np.array([all(line[i]==line[i+j] for j in range(k)) for i in range(n-k+1)])
        T=np.min([P[j:n-k+1+j,j:n-k+1+j] for j in range(k)],axis=0)
        i,j=np.triu_indices(n-k+1,k);m=ok[i]&ok[j];v=np.sort(T[i,j][m])[::-1];out[k]=v
    return out
def test(S,line,N=200,seed=1):
    n=len(S);base=np.arange(n);r=runs(S,base,line);rng=np.random.default_rng(seed);res={}
    stat=lambda v:v[:20].mean()
    A={k:stat(r[k]) for k in r};Z={k:[] for k in r}
    for _ in range(N):
        q=runs(S,rng.permutation(n),line)
        for k in q: Z[k].append(stat(q[k]))
    for k in A: res[k]=(round(A[k],3),round(np.mean(Z[k]),3),round((A[k]-np.mean(Z[k]))/np.std(Z[k]),1),round((np.array(Z[k])>=A[k]).mean(),3))
    return res
