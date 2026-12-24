"""Variants of the two short 1876 texts: one sign unreadable (each place in turn), each sign a null, text reversed, homophones allowed.
short_variants.py MODE NAME ; MODE = wild | null | rev | homo | ctrl2 (controls with two wrong signs) | ctrlh (controls, homophonic key)"""
import sys,random,numpy as np
from numba import njit
import short_solver as S
@njit(cache=True)
def runh(c,m,Q,rest,it,seed,T0):
    np.random.seed(seed); keys=np.zeros((rest,m),np.int64); O=np.zeros(rest)
    for r in range(rest):
        k=np.random.randint(0,26,m); s=S.sc(c,k,Q); b=s; bk=k.copy()
        for t in range(it):
            T=T0*(1-t/it)+.15; i=np.random.randint(m); a=k[i]; j=-1
            if np.random.random()<.4:
                j=np.random.randint(m); k[i]=k[j]; k[j]=a
            else: k[i]=np.random.randint(26)
            n=S.sc(c,k,Q)
            if n>=s or np.random.random()<np.exp((n-s)/T):
                s=n
                if s>b: b=s; bk[:]=k
            else:
                if j>=0: k[j]=k[i]
                k[i]=a
        O[r]=b; keys[r]=bk
    return O,keys
def homo(tok,rest=300,it=60000,seed=3):
    sy=list(dict.fromkeys(tok)); c=np.array([sy.index(x) for x in tok]); O,K=runh(c,len(sy),S.Q,rest,it,seed,3.)
    d={}
    for s,k in zip(O,K): d[''.join(S.AZ[k[i]] for i in c)]=float(s)
    return [(s,)+S.words(p)+(p,) for p,s in d.items()]
def show(o,tag,n=1):
    for r in sorted(o,key=lambda r:-(r[0]+r[1]))[:n]: print('%.1f %.1f %s | %s'%(r[0]+r[1],r[0],tag,r[2]),flush=True)
if __name__=='__main__':
    m=sys.argv[1]
    if m in('ctrl2','ctrlh'):
        ok=0
        for z,l in enumerate(S.CTRL):
            p=l.replace(' ','')[:46]; rnd=random.Random(z+50); k=list(S.AZ); rnd.shuffle(k); c=[k[S.AZ.index(x)] for x in p]
            if m=='ctrl2':
                for i in rnd.sample(range(46),2): c[i]=rnd.choice(c)
                o=S.solve(c,rest=300,seed=z)
            else:
                c=[(x+str(rnd.randrange(2)) if x in (k[4],k[0],k[14]) else x) for x in c]; o=homo(c,seed=z)
            b=max(o,key=lambda r:r[0]+r[1]); f=sum(x==y for x,y in zip(b[3],p))/46; ok+=f>.7; print('%.1f %.1f %.0f%% %s'%(b[0]+b[1],b[0],100*f,b[2]),flush=True)
        print(m,'solved (over 70%)',ok,'of',len(S.CTRL))
    for nm in sys.argv[2:]:
        t=S.TEXT[nm].split()
        if m=='wild':
            R=[]
            for i in range(len(t)):
                u=t[:]; u[i]='?'; o=S.solve(u,rest=120,seed=i); b=max(o,key=lambda r:r[0]+r[1]); R.append((b[0]+b[1],b[0],i,b[2]))
            for r in sorted(R,reverse=True)[:8]: print(nm,'wild %.1f %.1f pos %d %s'%r,flush=True)
        elif m=='null':
            R=[]
            for x in dict.fromkeys(t):
                u=[y for y in t if y!=x]; o=S.solve(u,rest=150,seed=4); b=max(o,key=lambda r:(r[0]+r[1])); R.append(((b[0]+b[1])/len(u),b[0]/len(u),x,len(u),b[2]))
            for r in sorted(R,reverse=True)[:6]: print(nm,'null %.2f %.2f %s n%d %s'%r,flush=True)
        elif m=='rev': show(S.solve(t[::-1],rest=600,seed=4),nm+' reversed',3)
        elif m=='homo':
            show(homo(t,rest=600),nm+' homophonic',6)
            for z in range(3): u=t[:]; random.Random(z).shuffle(u); show(homo(u,rest=300),nm+' shuffled homophonic')
