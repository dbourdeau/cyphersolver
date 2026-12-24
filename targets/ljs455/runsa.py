from sa import *
import sys,time
mode=sys.argv[1]; set_num_threads(5)
AMBS={'one':{}, 'al':{'A':'ال'}, 'alnr':{'A':'النر'}, 'null':{}}
drop=('A',) if mode=='null' else ()
C=corpus(); Q,p1=lm4(C,dict(jaldaki=1,jawbari=2,biruni=1,mansuri=1)); a_=AMBS[mode]
seq,names=load(drop=drop); K=len(names); amb,na=setup(names,a_); fq=freq(seq,K,na); p=p1x(p1,a_,na)
R,S,lam=10,40000,.5; t=time.time(); n=(seq>=0).sum()
def show(M):
    o=[]
    for x in seq:
        o.append('/' if x==-1 else ('' if x<=-2 else ('('+''.join(AL[c] for c in amb[x][:na[x]])+')' if na[x] else AL[M[x]])))
    return ''.join(o)
b,M=anneal(seq,K,amb,na,Q,p,fq,R,S,1,lam); i=b.argsort()[::-1]
print(mode,'REAL',b[i[:4]].round(1),'agree top2 %.2f'%np.mean([M[i[0]][x]==M[i[1]][x] for x in seq if x>=0]),show(M[i[0]]))
print({names[k]:AL[M[i[0]][k]] for k in np.argsort(-fq)[:14]})
rng=np.random.default_rng(3)
sh=[anneal(shuf(seq,rng),K,amb,na,Q,p,fq,R,S,50+r,lam)[0].max() for r in range(12)]; print(mode,'shuffled',np.round(sorted(sh)[::-1],1),'%.0fs'%(time.time()-t))
# positive control: real Arabic recipe text through a cipher with the same sign counts
T=C['jawbari'][-60000:]
def ctl(noise,r):
    n_=n; s0=rng.integers(0,len(T)-n_); x=T[s0:s0+n_]; merged=set(I[c] for c in a_.get('A','')) ; cl={}; z=[]
    names2=[('A' if c in merged else c) for c in x]
    order=[c for c,_ in sorted(((c,names2.count(c)) for c in set(names2)),key=lambda v:-v[1] if v[0]!='A' else 0) if c!='A']
    ex=max(0,K-len(order)-(1 if merged else 0)); hom={c:1 for c in order}
    for j in range(ex): hom[order[j%min(12,len(order))]]+=1
    lab=[c if c=='A' else (c,min(int(rng.exponential(.45)),hom[c]-1)) for c in names2]
    u=[];
    for v in lab:
        if v not in u: u.append(v)
    q=np.array([u.index(v) for v in lab]); m=rng.random(n_)<noise; q[m]=rng.permutation(q)[m]
    s2=seq.copy(); s2[s2>=0]=q; K2=len(u); am2=np.zeros((K2,4),dtype=np.int64); na2=np.zeros(K2,dtype=np.int64)
    if 'A' in u: am2[u.index('A')]=amb[names.index('A')]; na2[u.index('A')]=na[names.index('A')]
    f2=freq(s2,K2,na2); b2,M2=anneal(s2,K2,am2,na2,Q,p,f2,R,S,900+r,lam); g=M2[b2.argmax()]
    ok=[g[v]==c for v,c in zip(q,x) if na2[v]==0]; tr=np.zeros(K2,dtype=np.int64)
    return b2.max(),np.mean(ok),K2
for noise in (0,.06): print(mode,'control noise',noise,[(round(float(a),1),round(float(b),2),c) for a,b,c in (ctl(noise,r) for r in range(6))])
print('%.0fs'%(time.time()-t))
