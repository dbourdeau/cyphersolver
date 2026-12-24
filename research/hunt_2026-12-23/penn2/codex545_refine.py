"""Refinement of the Codex 545 key: 2 = null, start from the key found by codex545_syll.py, richer syllable list, low temperature.
python codex545_refine.py R I T0 seed [fixed units...]"""
import sys,re
import codex545_syll as S
from codex545_syll import *
KEY0="""05=a 4=i 39=r 53=o 16=e 61=l 07=n 10=t 88=u 36=c 80=- 71=s 06=sei 00=to 30=f 56=la 67=di 85=e 03=ma 35=p 82=per 84=a w5=e 60=il 91=con 63=c 37=ne 19=no a=no 75=g 17=s 83=ri 59=in 66=et 70=m 97=al 13=ti 51=ma 81=re 50=de 90=n 55=c 93=u 87=r 09=d 96=che 65=d 12=t 11=ni 79=ua 69=del 57=ra 01=st 0a=ta 77=h 62=ui 73=d 89=t 86=o w4=l 32=l 14=le 04=n 38=or 31=a 72=u 98=is 52=ca 02=li 74=b 33=m 18=er w9=t 78=b 58=d 92=i 34=fi 99=f"""
X=list(dict.fromkeys(MULT+'fi sei cento mille papa santo santa stato anco anche ancora più bene ogni questa qui qua cardinale duca principe signori segretario nuntio nunzio roma firenze'.replace('ù','u').split()))
def setup(ex=[]):
    global EL2,EC2,EN2
    EL2=['']+list(AL)+X; ml=max(map(len,EL2)); EC2=np.zeros((len(EL2),ml),np.int64); EN2=np.array([len(e) for e in EL2])
    for i,e in enumerate(EL2):
        for j,c in enumerate(e): EC2[i,j]=AL.index(c.replace('v','u').replace('j','i'))
setup()
@njit(cache=True)
def ann2(x,key,free,LP,K,EC,EN,iters,T0,T1,LAM,NUL,seed):
    np.random.seed(seed); K4=K**4; NE=len(EN); nt=len(key); occ=np.zeros(nt,np.int64)
    for v in x: occ[v]+=1
    key=key.copy(); c=np.zeros(NE,np.int64)
    def f(n): return n*np.log(n) if n>0 else 0.0
    def tot(key,c):
        P=0.0;M=0
        for e in range(NE): P+=f(c[e])
        for t in range(nt): M+=EN[key[t]]!=1
        return sc(x,key,LP,K,EC,EN,K4)-P-LAM*M-NUL*c[0]
    for t in range(nt): c[key[t]]+=occ[t]
    cur=tot(key,c); best=cur; bk=key.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters); t=free[np.random.randint(len(free))]; a=key[t]
        b=np.random.randint(1+K) if np.random.random()<0.5 else np.random.randint(NE)
        t2=-1
        if np.random.random()<0.2: t2=free[np.random.randint(len(free))]; b=key[t2]
        if a==b: continue
        key[t]=b; c[a]-=occ[t]; c[b]+=occ[t]
        if t2>=0: key[t2]=a; c[b]-=occ[t2]; c[a]+=occ[t2]
        n=tot(key,c)
        if n>=cur or np.random.random()<np.exp((n-cur)/T):
            cur=n
            if n>best: best=n;bk=key.copy()
        else:
            key[t]=a; c[a]+=occ[t]; c[b]-=occ[t]
            if t2>=0: key[t2]=b; c[b]+=occ[t2]; c[a]-=occ[t2]
    return best,bk
def go(R,I,T0,s0,fixed,key0=KEY0,drop='2',show=True):
    k0=dict(p.split('=') for p in key0.split()); real=[t for t in tk(A+B+C) if t not in drop]
    u={}; x=np.array([u.setdefault(t,len(u)) for t in real]); cn=Counter(real)
    key=np.array([EL2.index('' if k0[t]=='-' else k0[t]) for t in u]); free=np.array([u[t] for t in u if t not in fixed])
    base=sum(v*np.log(v) for v in cn.values()); r=sorted([ann2(x,key,free,LP,K,EC2,EN2,I,T0,.8,3.0,3.5,s0+s) for s in range(R)],key=lambda z:-z[0])
    print('score/unit',' '.join('%.3f'%((z[0]+base)/len(x)) for z in r))
    al=[{t:EL2[z[1][u[t]]] or '-' for t in u} for z in r]
    print(' '.join(f"{t}={'/'.join(dict.fromkeys(q[t] for q in al[:4]))}({cn[t]})" for t in sorted(u,key=lambda t:-cn[t])))
    k=al[0]
    for n,Y in(('A',A),('B',B),('C',C)): print(n,'.'.join(k.get(t,'') for t in tk(Y) if k.get(t,'')))
    return al
if __name__=='__main__': go(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5:])
