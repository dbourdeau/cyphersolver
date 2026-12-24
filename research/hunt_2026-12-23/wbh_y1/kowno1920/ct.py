import sys,time,math,random
import numpy as np
sys.path.insert(0,'C:/Users/dbour/cypher-hunt500b')
import numba as nb
from lang import lm
T=''.join(open('C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/h3_wbh_y1/kowno.txt').read().split())
m=lm.load('pl-modern')
t=''.join(' ' if c=='X' else ('o' if c in '0' else (c.lower() if c.isalpha() else ' ')) for c in T)
E=np.array([m.index[c] for c in t],dtype=np.int64)
tab=np.asarray(m.lp,dtype=np.float32).reshape(-1)
print(m.order,m.alpha,tab.shape,len(T))
A=len(m.alpha); O=m.order
@nb.njit(cache=True)
def score(x,tab,A,O):
    s=0.0;M=A**O;h=0
    for i in range(len(x)):
        h=(h*A+x[i])%M
        if i>=O-1: s+=tab[h]
    return s
@nb.njit(cache=True)
def read(E,order,k,out):
    n=len(E);r=n%k;q=n//k
    st=np.zeros(k,np.int64);p=0
    for j in range(k):
        c=order[j];st[c]=p;p+=q+(1 if c<r else 0)
    for i in range(n): out[i]=E[st[i%k]+i//k]
@nb.njit(cache=True)
def sa(E,k,tab,A,O,it,seed):
    np.random.seed(seed);n=len(E);o=np.random.permutation(k);out=np.zeros(n,np.int64)
    read(E,o,k,out);cur=score(out,tab,A,O);best=cur;bo=o.copy()
    for z in range(it):
        T=20.0*(1-z/it)+0.5;p=o.copy();r=np.random.random()
        if r<0.4:
            a=np.random.randint(k);b=np.random.randint(k);p[a],p[b]=p[b],p[a]
        else:
            a=np.random.randint(k);L=1+np.random.randint(max(1,k//2));b=np.random.randint(k)
            p=np.roll(p,-a);s=p[:L].copy();rest=p[L:].copy();
            if len(rest)==0: continue
            b=b%(len(rest)+1);p=np.concatenate((rest[:b],s,rest[b:]));p=np.roll(p,a if np.random.random()<0.7 else 0)
        read(E,p,k,out);v=score(out,tab,A,O)
        if v>=cur or np.random.random()<np.exp((v-cur)/T):
            o=p;cur=v
            if v>best:best=v;bo=o.copy()
    return best,bo
if __name__=='__main__':
    res=[]
    for k in range(2,41):
        b=max((sa(E,k,tab,A,O,60000 if k>8 else 20000,s) for s in range(6)),key=lambda q:q[0])
        out=np.zeros(len(E),np.int64);read(E,b[1],k,out)
        res.append((b[0]/len(E),k,b[1].tolist(),''.join(m.alpha[i] for i in out)))
        print(k,round(b[0]/len(E),3),flush=True)
    res.sort(reverse=True)
    for r in res[:4]:print(r)
