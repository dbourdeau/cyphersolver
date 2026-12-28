# Test: take only seven of the eight sign values of line 1 ("Theodoros echi"); let the search fill the other signs from lines 2-7 alone.
# Control: the same seven values dealt out to the seven signs in random order.
from ph import *
import sys
T=load('base');i0=T.index(None);R=T[i0+1:]   # lines 2-7 only
L1={'ο':'ο','th':'θ','ζ':'ε','β':'ρ','ς':'ς','χ':'χ','τ':'ι'}
segs=[[]]
for c in R:
    if c is None: segs.append([])
    elif c!='Q': segs[-1].append(c)
segs=[s for s in segs if s];fl=[c for s in segs for c in s];sy=sorted(set(fl));ix={c:i for i,c in enumerate(sy)}
ct=np.array([ix[c] for c in fl]);brk=np.cumsum([0]+[len(s) for s in segs])
d=np.load('m.npz');g,t3,b2,u1=d['g'],d['t'],d['b'],d['u']
@njit(cache=True)
def ann(ct,brk,key0,free,g,t3,b2,u1,N,seed):
    np.random.seed(seed);key=key0.copy();buf=np.zeros(400,np.int64);out=np.zeros(400,np.int64)
    for f in free:key[f]=np.random.randint(24)
    cur=total(ct,brk,key,g,t3,b2,u1,buf,out);best=cur;bk=key.copy()
    for it in range(N):
        T=6*(1-it/N)+.2;f=free[np.random.randint(len(free))];o=key[f];key[f]=np.random.randint(24);n=total(ct,brk,key,g,t3,b2,u1,buf,out)
        if n>=cur or np.random.random()<np.exp((n-cur)/T):
            cur=n
            if n>best:best=n;bk=key.copy()
        else:key[f]=o
    return best,bk
def solve(vals,runs,seed):
    key=np.zeros(24,np.int64);fx=[]
    for s,v in vals.items():
        if s in ix:key[ix[s]]=IX[v.replace('ς','σ')];fx.append(ix[s])
    free=np.array([i for i in range(len(sy)) if i not in fx]);b=(-1e9,None)
    for r in range(runs):
        s,k=ann(ct,brk,key,free,g,t3,b2,u1,12000,seed+r)
        if s>b[0]:b=(s,k)
    return b[0]/len(fl),' '.join(''.join(A[b[1][ix[c]]] for c in q) for q in segs)
s,x=solve(L1,12,1);print('true line-1 values %.3f %s'%(s,x))
rg=random.Random(int(sys.argv[1]));v=[];t=time.time();ks=list(L1)
while time.time()-t<45:
    p=list(L1.values());rg.shuffle(p)
    if p==list(L1.values()):continue
    v.append(solve(dict(zip(ks,p)),4,rg.randrange(10**8))[0])
print('random orders',len(v),'best %.3f mean %.3f'%(max(v),sum(v)/len(v)),'as good:',sum(a>=s for a in v))
