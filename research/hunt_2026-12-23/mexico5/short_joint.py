"""Do the short 1876 telegrams share a key? Joint simple-substitution search; and Bandala as a short-period shift cipher (periods 1-4, Vigenere and Beaufort)."""
import numpy as np, random
from numba import njit
import short_solver as S
CERV='h v n b j p b p b h b l j d j p u r h r j b j l b r g d b z b i ñ v p b c r h r ll b d b l j e u r h r j b'.split()
V=S.TEXT['vargas_b'].split()
for bn in ('bandala','bandala_b'):
    B=S.TEXT[bn].split()
    for n,t in (('vargas+'+bn,V+B),(bn+'+cervantes',B+CERV)):
        o=S.solve(t,rest=300,seed=2); b=max(o,key=lambda r:r[0]+r[1]); print('%s n=%d best %.2f a sign (sum %.2f) %s'%(n,len(t),max(o)[0]/len(t),(b[0]+b[1])/len(t),b[2]),flush=True)
o=S.solve(V+CERV,rest=300,seed=2); b=max(o,key=lambda r:r[0]+r[1]); print('vargas+cervantes n=%d best %.2f (sum %.2f) %s'%(len(V+CERV),max(o)[0]/len(V+CERV),(b[0]+b[1])/len(V+CERV),b[2]))
ok=0
for z in range(8):
    p=(S.CTRL[z].replace(' ','')[:46]+S.CTRL[z+8].replace(' ','')[:46]); k=list(S.AZ); random.Random(z).shuffle(k)
    o=S.solve([k[S.AZ.index(x)] for x in p],rest=100,seed=z); b=max(o,key=lambda r:r[0]+r[1]); ok+=sum(x==y for x,y in zip(b[3],p))/len(p)>.8
    if z<3: print('control pair %.2f (sum %.2f)'%(b[0]/len(p),(b[0]+b[1])/len(p)))
print('control pairs solved',ok,'of 8')
@njit(cache=True)
def per(c,p,sg,Q):
    N=26**p; best=-1e9; bk=0; ks=np.zeros(p,np.int64); I=np.arange(26); d=np.zeros(len(c),np.int64)
    for k in range(N):
        x=k
        for i in range(p): ks[i]=x%26; x//=26
        for i in range(len(c)): d[i]=(sg*c[i]+ks[i%p])%26
        s=S.sc(d,I,Q)
        if s>best: best=s;bk=k
    return best,bk
for bn in ('bandala','bandala_b'):
    c=np.array([S.AZ.index(x) for x in S.TEXT[bn].split()])
    for p in (1,2,3,4):
        for sg in (1,-1):
            s,k=per(c,p,sg,S.Q); ks=[(k//26**i)%26 for i in range(p)]; d=''.join(S.AZ[(sg*x+ks[i%p])%26] for i,x in enumerate(c)); print(bn,'period',p,'sign',sg,'%.1f'%s,d,flush=True)
