import numpy as np, sys, time
from numba import njit,prange
from units import U,T
from dbl import seqs
from prep import IX,AL
txt={n:np.array([IX[c] for c in open(f'corpus/{n}.let',encoding='utf8').read()]) for n in ['jaldaki','jawbari','mansuri','biruni','baytar']}
W={'jaldaki':4,'jawbari':2,'mansuri':1,'biruni':1,'baytar':1}
HELD=60000   # last part of jaldaki and jawbari kept out of the model, used for controls
L=28
c5=np.zeros(L**5)
for n,a in txt.items():
    a=a[:-HELD] if n in('jaldaki','jawbari') else a
    np.add.at(c5,(((a[:-4]*L+a[1:-3])*L+a[2:-2])*L+a[3:-1])*L+a[4:],W[n])
c5=c5.reshape((L,)*5); c4=c5.sum(0);c3=c4.sum(0);c2=c3.sum(0);c1=c2.sum(0)
p=(c1+1)/(c1.sum()+L); P1=p
for c,k in((c2,10),(c3,8),(c4,6),(c5,5)): p=(c+k*p[None])/(c.sum(-1,keepdims=True)+k)
Q=np.log(p).astype(np.float32).ravel()
@njit(fastmath=True)
def full(s,m,Q):
    t=0.0
    for i in range(len(s)-4):
        if s[i]<0 or s[i+1]<0 or s[i+2]<0 or s[i+3]<0 or s[i+4]<0: continue
        t+=Q[(((m[s[i]]*28+m[s[i+1]])*28+m[s[i+2]])*28+m[s[i+3]])*28+m[s[i+4]]]
    return t
@njit(parallel=True,fastmath=True)
def sa(s,K,Q,P1,R,steps,seed,lam):
    f=np.zeros(K)
    for x in s:
        if x>=0:f[x]+=1
    N=f.sum();best=np.full(R,-1e18);M=np.zeros((R,K),np.int64)
    for r in prange(R):
        np.random.seed(seed+r);m=np.random.randint(0,28,K);u=np.zeros(28)
        for k in range(K):u[m[k]]+=f[k]
        def pen(u):
            z=0.0
            for c in range(28):z-=lam*(u[c]-N*P1[c])**2/(N*P1[c]+1)
            return z
        cur=full(s,m,Q)+pen(u);b=cur;bm=m.copy()
        for it in range(steps):
            t=5.0*(0.3/5.0)**(it/steps);k=np.random.randint(K);k2=-1;o=m[k]
            if np.random.random()<.4:
                k2=np.random.randint(K);o2=m[k2]
                if o2==o:continue
                m[k]=o2;m[k2]=o
            else:m[k]=np.random.randint(28)
            u[:]=0
            for q in range(K):u[m[q]]+=f[q]
            v=full(s,m,Q)+pen(u)
            if v>=cur or np.random.random()<np.exp((v-cur)/t):
                cur=v
                if v>b:b=v;bm=m.copy()
            else:
                if k2>=0:m[k2]=o2
                m[k]=o
        best[r]=b;M[r]=bm
    return best,M
def enc(S):
    names=[];o=[]
    for s in S:
        for x in s:
            if x not in names:names.append(x)
            o.append(names.index(x))
        o+=[-1]
    return np.array(o,np.int64),names
def shuf(s,rng):
    q=s.copy();i=np.where(q>=0)[0];q[i]=rng.permutation(q[i]);return q
def control(lens,K,err,rng):
    a=txt[rng.choice(['jaldaki','jawbari'])][-HELD:];n=sum(lens);i=rng.integers(len(a)-n);pt=a[i:i+n]
    cnt=np.bincount(pt,minlength=28);h=(cnt>0).astype(int)
    while h.sum()<K:
        h[np.argmax(np.where(h<cnt,cnt/(h+.0+1e-9),-1))]+=1
    off=np.cumsum(h)-h;ct=np.array([off[c]+rng.integers(h[c]) for c in pt])
    e=rng.random(n)<err;ct[e]=rng.integers(0,h.sum(),e.sum())
    _,ct=np.unique(ct,return_inverse=True);o=[];t=[];j=0
    for l in lens:o+=list(ct[j:j+l])+[-1];t+=list(pt[j:j+l])+[-1];j+=l
    return np.array(o,np.int64),np.array(t)
R,ST=24,int(sys.argv[2]) if len(sys.argv)>2 else 150000
def best(s,seed=1):
    K=s.max()+1;b,M=sa(s,K,Q,P1,R,ST,seed,1.0);i=b.argmax();return b[i],M[i],b
if __name__=='__main__':
    rng=np.random.default_rng(3);mode=sys.argv[1];S=seqs(mode)
    lens=[len(x) for x in S]
    for nm,SS in((mode,S),(mode+' reversed',[x[::-1] for x in S])):
        s,names=enc(SS);t0=time.time();v,m,b=best(s)
        sh=[best(shuf(s,rng),50+i)[0] for i in range(20)]
        print(nm,'n',(s>=0).sum(),'K',len(names),'REAL %.1f'%v,'runs',np.sort(b)[::-1][:4].round(1),'rank',1+sum(x>=v for x in sh),'of 21; shuffles max %.1f mean %.1f'%(max(sh),np.mean(sh)),'%.0fs'%(time.time()-t0),flush=True)
        print('   ',''.join('/' if x<0 else AL[m[x]] for x in s),flush=True)
    K=len(names)
    for err in(0,.06):
        for j in range(8):
            c,t=control(lens,K,err,rng);v,m,b=best(c,7);ok=np.mean([m[x]==y for x,y in zip(c,t) if x>=0])
            sh=[best(shuf(c,rng),90+i)[0] for i in range(6)]
            print('control err',err,'letters right %.2f'%ok,'score %.1f'%v,'rank',1+sum(x>=v for x in sh),'of 7',flush=True)
