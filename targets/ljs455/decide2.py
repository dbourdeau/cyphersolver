from sa import *
import sys
fn=sys.argv[1]; set_num_threads(5); C=corpus(); Q,p1=lm4(C,dict(jaldaki=1,jawbari=2,biruni=1,mansuri=1)); R,S,lam=8,30000,.5
seq,names=load(fn); K=len(names); n=(seq>=0).sum()
def best(q,Kq):
    z=np.zeros(Kq,dtype=np.int64); b,M=anneal(q,Kq,np.zeros((Kq,4),dtype=np.int64),z,Q,p1,freq(q,Kq,z),R,S,1,lam); return b.max(),M[b.argmax()]
def test(q,Kq,ns,seed):
    r,M=best(q,Kq); rng=np.random.default_rng(seed); sh=np.array([best(shuf(q,rng),Kq)[0] for _ in range(ns)]); return 'real %.1f max %.1f z %.2f rank %d/%d'%(r,sh.max(),(r-sh.mean())/sh.std(),(sh>=r).sum()+1,ns+1),M
print(fn,'signs',n,'classes',K,test(seq,K,20,5)[0],flush=True)
fr=np.sort(np.bincount(seq[seq>=0],minlength=K))[::-1]
T=C['jawbari'][-60000:]; rng=np.random.default_rng(41)
for rep in range(6):
    noise=(0,.06)[rep%2]; s0=rng.integers(0,len(T)-n); x=T[s0:s0+n]; order=[int(c) for c in np.argsort(-np.bincount(x,minlength=L)) if (x==c).any()]
    hom={c:1 for c in order}
    for j in range(max(0,K-len(order))): hom[order[j%16]]+=1
    lab=[(int(c),min(int(rng.exponential(.6)),hom[int(c)]-1)) for c in x]; u=list(dict.fromkeys(lab)); q=np.array([u.index(v) for v in lab])
    m=rng.random(n)<noise; q[m]=rng.permutation(q)[m]; s2=seq.copy(); s2[s2>=0]=q
    t,g=test(s2,len(u),8,rep); print('  CONTROL noise',noise,'classes',len(u),t,'letters right %.2f'%np.mean(g[q]==x),flush=True)
