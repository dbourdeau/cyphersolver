from sa import *
import sys
part=int(sys.argv[1]); set_num_threads(4); C=corpus(); Q,p1=lm4(C,dict(jaldaki=1,jawbari=2,biruni=1,mansuri=1)); R,S,lam=8,30000,.5
seq,names=load(); K=len(names); n=(seq>=0).sum(); amb0=np.zeros((K,4),dtype=np.int64); na0=np.zeros(K,dtype=np.int64)
def best(q,Kq): 
    z=np.zeros(Kq,dtype=np.int64); b,M=anneal(q,Kq,np.zeros((Kq,4),dtype=np.int64),z,Q,p1,freq(q,Kq,z),R,S,1,lam); return b.max(),M[b.argmax()],np.sort(b)[::-1]
def part_shuf(q,keep,rng):
    q=q.copy(); i=np.array([j for j in range(len(q)) if q[j]>=0 and q[j] not in keep]); q[i]=rng.permutation(q[i]); return q
def test(q,Kq,keep,ns,seed):
    r,M,bs=best(q,Kq); rng=np.random.default_rng(seed); sh=np.array([best(part_shuf(q,keep,rng),Kq)[0] for _ in range(ns)])
    return r,sh.max(),(r-sh.mean())/sh.std(),(sh>=r).sum(),M,bs
if part==0:
    for keep in (('A',),('A','H')):
        r=test(seq,K,[names.index(x) for x in keep],30,5); print('REAL keep',keep,'real %.1f max %.1f z %.2f rank %d/31'%(r[0],r[1],r[2],r[3]+1),r[5][:4].round(0),flush=True)
else:
    T=C['jawbari'][-60000:]; rng=np.random.default_rng(40+part)
    for rep in range(3):
        noise=(0,.06,.12)[rep]; s0=rng.integers(0,len(T)-n); x=T[s0:s0+n]; order=[int(c) for c in np.argsort(-np.bincount(x,minlength=L)) if (x==c).any()]
        hom={c:1 for c in order}
        for j in range(max(0,K-len(order))): hom[order[2+j%10]]+=1      # alif and lam keep one sign, as here
        lab=[(int(c),min(int(rng.exponential(.45)),hom[int(c)]-1)) for c in x]; u=list(dict.fromkeys(lab)); q=np.array([u.index(v) for v in lab])
        m=rng.random(n)<noise; q[m]=rng.permutation(q)[m]; s2=seq.copy(); s2[s2>=0]=q
        keep=[k for k,v in enumerate(u) if v[0] in (I['ا'],I['ل'])]; r=test(s2,len(u),keep,8,rep)
        g=r[4]; print('CONTROL noise',noise,'classes',len(u),'real %.1f max %.1f z %.2f rank %d/9'%(r[0],r[1],r[2],r[3]+1),'letters right %.2f'%np.mean(g[q]==x),flush=True)
