"""Solver with the 4-letter model mixed with the author's own clear pages (v.77-78, read by the model). Held-out test, shuffles, then variants for 2698."""
import sys,random,collections,numpy as np,numba as nb
from concurrent.futures import ProcessPoolExecutor
from fast import tot,MN
from noise_test import rd,LEN
P=[l.replace(' ','').replace('ة','ه').replace('ى','ي') for l in open('../clear_pages.txt',encoding='utf-8') if l.strip()]
A=MN.A; ai={c:i for i,c in enumerate(MN.alpha)}
P=[''.join(c for c in l if c in ai) for l in P]
def mix(pages,w=14.):
    """each context: (w * general model + counts from the author's pages, backed off by context length) renormalised"""
    G=np.exp(MN.lp.astype(np.float64)).reshape(A,A,A,A); G/=G.sum(-1,keepdims=True); L=G.mean((0,1,2))[None].repeat(1,0)
    prev=None
    for n in (1,2,3,4):
        C=np.zeros((A,)*n)
        for p in pages:
            for i in range(len(p)-n+1): C[tuple(ai[c] for c in p[i:i+n])]+=1
        prior=np.full((A,)*n,1/A) if n==1 else np.broadcast_to(prev,(A,)*n)
        prev=(C+5*prior)/(C.sum(-1,keepdims=True)+5)
        last=C
    lam=.5; return np.log(lam*G+(1-lam)*prev).reshape(-1)
@nb.njit(cache=False)
def ann(x,sg,lp,A,S,I,seed,T0,free,pen):
    np.random.seed(seed); p=np.random.permutation(A); k=p.copy(); cnt=np.zeros(A)
    for i in range(S): cnt[k[i]]+=1
    c=tot(x,sg,k,lp,A); bc=c; bk=k.copy()
    for i in range(I):
        T=T0*(1-i/I)+.2; a=np.random.randint(S)
        if free and np.random.random()<.5:
            o=k[a]; l=np.random.randint(A)
            if l==o: continue
            e=pen*((cnt[l]>0)*1.-(cnt[o]>1)*1.); k[a]=l; d=tot(x,sg,k,lp,A)
            cc=c-e_total(cnt,pen,S); dd=d-e_total(cnt,pen,S)-e
            if dd>cc or np.random.random()<np.exp((dd-cc)/T): c=d; cnt[o]-=1; cnt[l]+=1
            else: k[a]=o
        else:
            b=np.random.randint(S if free else A)
            if a==b: continue
            k[a],k[b]=k[b],k[a]; d=tot(x,sg,k,lp,A)
            if d>c or np.random.random()<np.exp((d-c)/T): c=d
            else: k[a],k[b]=k[b],k[a]
        v=c-(e_total(cnt,pen,S) if free else 0.)
        if v>bc or i==0: bc=v; bk=k.copy()
    return bc,bk
@nb.njit(cache=False)
def e_total(cnt,pen,S):
    s=0.
    for v in cnt:
        if v>1: s+=pen*(v-1)
    return s
def solve(segs,lp,R=30,I=60000,free=False,pen=6.):
    segs=[g for g in segs if len(g)>3]; sy=[c for c,_ in collections.Counter(c for g in segs for c in g).most_common()]; ix={c:i for i,c in enumerate(sy)}
    x=np.array([ix[c] for g in segs for c in g]); sg=np.array([0]+list(np.cumsum([len(g) for g in segs]))); n=sum(len(g)-3 for g in segs)
    r=sorted((ann(x,sg,lp,A,len(sy),I,s,8.,free,pen) for s in range(R)),key=lambda t:-t[0])
    out=[]
    for c,k in r:
        t=' / '.join(''.join(MN.alpha[k[ix[c2]]] for c2 in g) for g in segs)
        if t not in [o[1] for o in out]: out.append((c/n,t,{s:MN.alpha[k[ix[s]]] for s in sy}))
    return out[:3]
S0=[[{'G':'B'}.get(c,c) for c in g] for g in rd('../transcription.txt')]; SG=rd('../transcription.txt')
def cut(t):
    s=[];i=0
    for l in LEN: s.append(t[i:i+l]); i+=l
    return s
def job(a):
    kind,arg=a; full=mix(P)
    if kind=='held-out':
        pg,p=arg; lp=mix([q for i,q in enumerate(P) if i!=pg]); rng=random.Random(pg+int(100*p)); t=list(P[pg][200:200+sum(LEN)]); L=sorted(set(t)); t2=[rng.choice(L) if rng.random()<p else c for c in t]
        r=solve(cut(t2),lp)[0]; return kind,arg,r[0],sum(r[2].get(c)==c for c in t)/len(t),r[1][:80]
    if kind=='shuffle':
        f=[c for g in S0 for c in g]; random.Random(arg).shuffle(f); r=solve(cut(f),full)[0]; return kind,arg,r[0],0,''
    if kind=='null': return kind,arg,*[(r[0],0,r[1]) for r in solve([[c for c in g if c!=arg] for g in S0],full)[:1]][0]
    s={'2698':S0,'B/G apart':SG,'backwards':[g[::-1] for g in S0],'shared letters':S0,'shared, backwards':[g[::-1] for g in S0]}[arg]
    return kind,arg,[(round(r[0],3),r[1]) for r in solve(s,full,R=60,free='shared' in arg)]
if __name__=='__main__':
    J=[('held-out',(g,p)) for g in (0,1) for p in (0,.1,.15,.2)]+[('shuffle',i) for i in range(12)]+[('null',c) for c in '2poBrQbZ7']+[('text',n) for n in ('2698','B/G apart','backwards','shared letters','shared, backwards')]
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(job,J):
            if r[0]=='text':
                print(r[1]); [print('   ',*x) for x in r[2]]
            else: print(r[0],r[1],round(r[2],3),f'{r[3]:.0%}' if r[0]=='held-out' else '',r[4][:120])
