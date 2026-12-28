"""Two-state HMM (vowel/consonant test): log-likelihood gain per token over a unigram model, against shuffles."""
import sys,re,random,numpy as np, numba as nb
def load(f):
    r=[]
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        for p in re.split(r'\[[^\]]*\]',l):
            t=[x for x in p.split() if x!='.']
            if t: r.append(t)
    return r
@nb.njit
def em(x,st,S,seed,it):
    np.random.seed(seed); K=2; A=np.array([[.3,.7],[.7,.3]]); B=np.random.random((K,S))+.5
    for k in range(K): B[k]/=B[k].sum()
    pi=np.array([.5,.5]); n=len(x); ll=0.
    for _ in range(it):
        al=np.zeros((n,K)); c=np.zeros(n); be=np.zeros((n,K)); ll=0.
        for i in range(n):
            for k in range(K):
                p=pi[k] if st[i] else al[i-1,0]*A[0,k]+al[i-1,1]*A[1,k]
                al[i,k]=p*B[k,x[i]]
            c[i]=al[i].sum(); al[i]/=c[i]; ll+=np.log(c[i])
        for i in range(n-1,-1,-1):
            if i==n-1 or st[i+1]: be[i]=1.
            else:
                for k in range(K): be[i,k]=(A[k,0]*B[0,x[i+1]]*be[i+1,0]+A[k,1]*B[1,x[i+1]]*be[i+1,1])/c[i+1]
        g=al*be; X=np.full((K,K),.5); nB=np.full((K,S),.02); np_=np.full(K,.5)
        for i in range(n):
            s=g[i].sum()
            for k in range(K):
                nB[k,x[i]]+=g[i,k]/s
                if st[i]: np_[k]+=g[i,k]/s
                elif True:
                    for j in range(K): X[j,k]+=al[i-1,j]*A[j,k]*B[k,x[i]]*be[i,k]/c[i]
        for k in range(K): A[k]=X[k]/X[k].sum(); B[k]=nB[k]/nB[k].sum()
        pi=np_/np_.sum()
    return ll,A,B
def best(r,R=25):
    s=sorted({t for q in r for t in q}); ix={t:i for i,t in enumerate(s)}
    x=np.array([ix[t] for q in r for t in q]); st=np.array([i==0 for q in r for i in range(len(q))])
    f=np.bincount(x)/len(x); u=np.log(f)[x].sum(); b=max((em(x,st,len(s),k,150) for k in range(R)),key=lambda z:z[0]); return (b[0]-u)/len(x),b,s,x
if __name__!="__main__": sys.argv=sys.argv[:1]
rnd=random.Random(3)
for f in sys.argv[1:]:
    r=load(f); g,b,s,x=best(r); sh=[]
    for _ in range(20):
        fl=[t for q in r for t in q]; rnd.shuffle(fl); k=0; q2=[]
        for q in r: q2.append(fl[k:k+len(q)]); k+=len(q)
        sh.append(best(q2,8)[0])
    print(f.split('/')[-1],'gain/token %.4f'%g,'shuffled %.4f sd %.4f'%(np.mean(sh),np.std(sh)),'z %.1f'%((g-np.mean(sh))/np.std(sh)),'A',np.round(b[1],2).tolist())
    if 'v2' in f or len(sys.argv)<4:
        for k in (0,1): print('  state',k,' '.join('%s%d'%(s[i],(x==i).sum()) for i in np.argsort(-np.bincount(x)) if b[2][k,i]>b[2][1-k,i]*1.5))
