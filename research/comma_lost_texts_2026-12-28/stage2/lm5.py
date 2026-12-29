import numpy as np,numba as nb
N=26**5
@nb.njit
def count(a,c5):
    for i in range(4,len(a)):
        c5[(((a[i-4]*26+a[i-3])*26+a[i-2])*26+a[i-1])*26+a[i]]+=1
def build(chunks):
    c5=np.zeros(N,np.float64)
    for a in chunks:count(a.astype(np.int64)-97,c5)
    c4=c5.reshape(26**4,26);p=np.full((1,26),1/26)
    def step(c,p,k):
        t=c.sum(1,keepdims=True);return (c+k*p)/(t+k)
    lv=[c5.reshape(26**j,-1,26) for j in range(5)]
    P=np.full((1,26),1/26)
    for j in range(5):
        c=c5.reshape((26,)*5).sum(axis=tuple(range(4-j))).reshape(-1,26)
        P=step(c,np.tile(P,(c.shape[0]//P.shape[0],1)),20 if j else 1)
    return np.log2(P).astype(np.float32).ravel()
@nb.njit(nogil=True)
def score(a,start,n,W,l,out):
    for w in range(len(out)):
        s=start+w*W;e=min(start+n,s+W);t=0.;k=0
        for i in range(s+4,e):
            t+=l[(((np.int64(a[i-4]-97)*26+a[i-3]-97)*26+a[i-2]-97)*26+a[i-1]-97)*26+a[i]-97];k+=1
        out[w]=t/k if k>200 else -9
@nb.njit(nogil=True)
def score3(a,start,n,W,l,out):
    # l: (N,3) tables side by side; every 2nd letter is enough for a 4000-letter block
    for w in range(out.shape[0]):
        s=start+w*W;e=min(start+n,s+W);t0=0.;t1=0.;t2=0.;k=0
        for i in range(s+4,e,2):
            j=(((np.int64(a[i-4]-97)*26+a[i-3]-97)*26+a[i-2]-97)*26+a[i-1]-97)*26+a[i]-97
            t0+=l[j,0];t1+=l[j,1];t2+=l[j,2];k+=1
        if k>200:out[w,0]=t0/k;out[w,1]=t1/k;out[w,2]=t2/k
        else:out[w,:]=-9
