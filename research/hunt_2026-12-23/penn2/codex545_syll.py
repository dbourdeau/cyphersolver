"""Wider model: a unit may be a null, a letter, a syllable or a short word. score = LM5(text) - sum c_e log c_e - LAM per multi-letter unit type.
python codex545_syll.py real|ctrl|shuf|A|BC [restarts] [iters] [seed0]"""
import sys,numpy as np
from numba import njit
from collections import Counter
from codex545_solve import LP,AL,K,A,B,C,TXT,letters,tk
MULT='che non per con qu di de da la le lo li il in re ra ri ro ta te ti to na ne ni no sa se si so ma me mi mo ca ce ci co pa pe pi po ua ue ui uo ba be bi bo fa fe fi fo ga ge gi go gn gli ch st ss tt ll et del al ha su un el er en an ar or es is quel quello questo sua suo nostro signore nte nti ente pre pro par par str sta ste sti sto tra tro ment ess all del dal col ho ne tta tto cos cu tu fu lu nu du mu gu ru pu bu za zi ze zo ia io ie ua'.split(); MULT=list(dict.fromkeys(MULT))
EL=['']+list(AL)+MULT; NE=len(EL); ML=max(map(len,EL))
NUL=3.5  # cost of a null unit: -log of its assumed share, 3 per cent
EC=np.zeros((NE,ML),np.int64); EN=np.array([len(e) for e in EL])
for i,e in enumerate(EL):
    for j,c in enumerate(e): EC[i,j]=AL.index(c)
@njit(cache=True)
def sc(x,key,LP,K,EC,EN,K4):
    s=0.0;ctx=0;m=0
    for i in range(len(x)):
        e=key[x[i]]
        for j in range(EN[e]):
            ctx=(ctx%K4)*K+EC[e,j]; m+=1
            if m>4: s+=LP[ctx]
    return s
@njit(cache=True)
def ann(x,nt,LP,K,EC,EN,pr,iters,T0,T1,LAM,seed):
    np.random.seed(seed); K4=K**4; NE=len(EN)
    occ=np.zeros(nt,np.int64)
    for v in x: occ[v]+=1
    key=np.zeros(nt,np.int64); cu=np.cumsum(pr); c=np.zeros(NE,np.int64)
    for t in range(nt): key[t]=1+np.random.randint(K)
    for t in range(nt): c[key[t]]+=occ[t]
    def f(n): return n*np.log(n) if n>0 else 0.0
    P=0.0
    for e in range(NE): P+=f(c[e])
    M=0
    for t in range(nt): M+=EN[key[t]]!=1
    ls=sc(x,key,LP,K,EC,EN,K4); cur=ls-P-LAM*M-NUL*c[0]; best=cur; bk=key.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters); t=np.random.randint(nt); a=key[t]; t2=-1
        if np.random.random()<0.75: b=min(NE-1,np.searchsorted(cu,np.random.random()))
        else: t2=np.random.randint(nt); b=key[t2]
        if a==b: continue
        dc=occ[t]-(occ[t2] if t2>=0 else 0)
        P2=P-f(c[a])-f(c[b])+f(c[a]-dc)+f(c[b]+dc); M2=M
        if t2<0: M2+=int(EN[b]!=1)-int(EN[a]!=1)
        key[t]=b
        if t2>=0: key[t2]=a
        ls2=sc(x,key,LP,K,EC,EN,K4); n=ls2-P2-LAM*M2-NUL*(c[0]-(dc if a==0 else 0)+(dc if b==0 else 0))
        if n>=cur or np.random.random()<np.exp((n-cur)/T):
            cur=n;P=P2;M=M2;c[a]-=dc;c[b]+=dc
            if cur>best: best=cur;bk=key.copy()
        else:
            key[t]=a
            if t2>=0: key[t2]=b
    return best,bk
pr=np.array([0.05]+[0.65/K]*K+[0.30/len(MULT)]*len(MULT))
def run(x,R,I,s0=0,truth=None,show=400,LAM=3.0):
    nt=int(x.max())+1; r=[]
    for s in range(R):
        b,k=ann(x,nt,LP,K,EC,EN,pr,I,15.0,1.0,LAM,s0+s); r.append((b,k))
    r.sort(key=lambda z:-z[0]); base=sum(v*np.log(v) for v in Counter(x.tolist()).values())
    print('n',len(x),'t',nt,'score/unit',' '.join('%.3f'%((z[0]+base)/len(x)) for z in r))
    if truth is not None: print('  units right %.0f%%'%(100*np.mean([EL[r[0][1][i]]==e for i,e in zip(x,truth)])))
    if len(r)>1: print('  best two agree %.0f%%'%(100*np.mean(r[0][1][x]==r[1][1][x])))
    print('  ','.'.join(EL[r[0][1][i]] for i in x)[:show*2],flush=True); return r
def ctrl(n,counts,seed,nsyl=25,null=0.03):
    r=np.random.default_rng(seed); p=r.integers(3000000,len(TXT)-20000); t=letters(TXT[p:p+9000]); syl=set(r.choice(MULT,nsyl,replace=False)); out=[];i=0
    while len(out)<n:
        if r.random()<null: out.append(''); continue
        for L in range(ML,0,-1):
            if t[i:i+L] in syl or L==1: out.append(t[i:i+L]); i+=L; break
    f=Counter(out); nt=len(counts); sl={e:1 for e in f}
    while sum(sl.values())<nt: e=max(f,key=lambda e:f[e]/sl[e]); sl[e]+=1
    ids={}; x=[ids.setdefault((e,int(min(sl[e]-1,r.geometric(0.4)-1))),len(ids)) for e in out]
    return np.array(x),out
if __name__=='__main__':
    m=sys.argv[1]; R=int(sys.argv[2]); I=int(sys.argv[3]); s0=int(sys.argv[4]) if len(sys.argv)>4 else 0
    real=tk({'A':A,'BC':B+C}.get(m,A+B+C)); u={}; x=np.array([u.setdefault(t,len(u)) for t in real])
    if m=='ctrl':
        for s in range(3):
            y,o=ctrl(len(x),Counter(real),s+s0); run(y,R,I,0,o)
            print('   truth','.'.join(o)[:200])
    elif m=='shuf':
        g=np.random.default_rng(s0); run(g.permutation(x),R,I)
    else:
        r=run(x,R,I,s0,show=2500)
        c=Counter(real); print(' '.join(f'{t}={EL[r[0][1][u[t]]] or "-"}({c[t]})' for t in sorted(u,key=lambda t:-c[t])))
