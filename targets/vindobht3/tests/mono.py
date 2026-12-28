import numpy as np,sys
from prep import norm,I,A
from multiprocessing import Pool
z=np.load('gk.npz');L=z['l4']
def sc(x):return float(L[x[:-3],x[1:-2],x[2:-1],x[3:]].mean())
def solve(a):
    x,seed,n=a;r=np.random.default_rng(seed);best=-99;bk=None
    f=np.argsort(-np.bincount(x,minlength=24));g=np.argsort(-z['p1'])
    for t in range(n):
        k=np.empty(24,int);k[f]=g
        for _ in range(0 if t==0 else 6):
            i,j=r.integers(24,size=2);k[i],k[j]=k[j],k[i]
        s=sc(k[x]);imp=True
        while imp:
            imp=False
            for i in range(23):
                for j in range(i+1,24):
                    k[i],k[j]=k[j],k[i];u=sc(k[x])
                    if u>s+1e-9:s=u;imp=True
                    else:k[i],k[j]=k[j],k[i]
        if s>best:best=s;bk=k.copy()
    return best,bk
if __name__=='__main__':
    ls=[l.split(' ',1) for l in open('wessely.txt',encoding='utf8').read().split('\n') if l.strip()]
    x=np.array([I[c] for c in norm(''.join(l[1] for l in ls))]);n=len(x)
    G=np.load('gkx.npy').astype(int);r=np.random.default_rng(1)
    cnt=np.bincount(x,minlength=24);print('letters',n,'IC*24',round(24*(cnt*(cnt-1)).sum()/n/(n-1),3))
    s=[];ic=[]
    for _ in range(3000):
        i=r.integers(len(G)-n);y=G[i:i+n];s.append(sc(y));c=np.bincount(y,minlength=24);ic.append(24*(c*(c-1)).sum()/n/(n-1))
    print('as it stands',round(sc(x),3),'| real Greek 1/50/99%',np.percentile(s,[1,50,99]).round(3),'IC',np.percentile(ic,[1,50,99]).round(3))
    print('shuffled letters',np.mean([sc(r.permutation(x)) for _ in range(500)]).round(3),'| reversed',round(sc(x[::-1]),3))
    jobs=[(x,7,16)]
    for q in range(4):
        i=r.integers(len(G)-n);jobs.append((r.permutation(24)[G[i:i+n]],q,16))
    for q in range(4):jobs.append((r.permutation(x),q,16))
    with Pool(6) as P:R=P.map(solve,jobs)
    print('tablet solved',round(R[0][0],3),''.join(A[c] for c in R[0][1][x])[:120])
    print('controls: enciphered Greek',[round(a,3) for a,_ in R[1:5]],'shuffled',[round(a,3) for a,_ in R[5:]])
