"""homo5: homophonic search on the army model. Letters a-z, '#' at cipher/clear edges. Score = log-probability minus a letter-frequency penalty."""
import sys,re,numpy as np,concurrent.futures as cf,os,unicodedata
from numba import njit
L5=np.load('L5.npy',mmap_mode='r')
def segs(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))
    o=[26];pv=0
    for m in re.finditer(r'\d+|[a-z]+',t):
        w=m[0];d=w.isdigit()
        if pv and (d!=pv-1) :o.append(26)
        if d:o.append(100+int(w))
        else:o+=[ord(c)-97 for c in w]
        pv=1+d
    return np.array(o+[26],np.int64)
@njit
def sa(s,sy,pos,st,m,L,FR,it,seed,W,Th,k0):
    np.random.seed(seed);n=len(s);cf_=np.cumsum(FR);k=k0.copy();cn=np.zeros(m);cl=np.zeros(26);N=0.
    for x in range(m):
        cn[x]=st[x+1]-st[x];N+=cn[x]
        if k[x]<0:k[x]=min(25,np.searchsorted(cf_,np.random.random()))
        cl[k[x]]+=cn[x]
    p=s.copy()
    for i in range(n):
        if sy[i]>=0:p[i]=k[sy[i]]
    mark=np.zeros(n,np.int64);tick=0
    def g(i):
        return L[p[i-4],p[i-3],p[i-2],p[i-1],p[i]] if i>=4 else 0.
    def loc(a,b,tick):
        v=0.
        for x in(a,b):
            if x<0:continue
            for j in range(st[x],st[x+1]):
                q=pos[j]
                for i in range(q,min(n,q+5)):
                    if mark[i]!=tick:mark[i]=tick;v+=g(i)
        return v
    pen=0.
    for l in range(26):pen+=W*(cl[l]-N*FR[l])**2/(N*FR[l]+1)
    tot=0.
    for i in range(4,n):tot+=g(i)
    best=tot-pen;bp=p.copy();bt=tot
    for t in range(it):
        T=Th*(1-t/it)+.25;a=np.random.randint(m);b=-1;ka=k[a];na=min(25,np.searchsorted(cf_,np.random.random()))
        if np.random.random()<.4:b=np.random.randint(m);na=k[b]
        if na==ka:continue
        tick+=1;v0=loc(a,b,tick);tick+=1
        cl[ka]-=cn[a];cl[na]+=cn[a]
        for j in range(st[a],st[a+1]):p[pos[j]]=na
        if b>=0:
            cl[na]-=cn[b];cl[ka]+=cn[b]
            for j in range(st[b],st[b+1]):p[pos[j]]=ka
        v1=loc(a,b,tick);pn=0.
        for l in range(26):pn+=W*(cl[l]-N*FR[l])**2/(N*FR[l]+1)
        d=v1-v0-pn+pen
        if d>=0 or np.random.random()<np.exp(d/T):
            pen=pn;tot+=v1-v0;k[a]=na
            if b>=0:k[b]=ka
            if tot-pen>best:best=tot-pen;bp=p.copy();bt=tot
        else:
            cl[ka]+=cn[a];cl[na]-=cn[a]
            for j in range(st[a],st[a+1]):p[pos[j]]=ka
            if b>=0:
                cl[na]+=cn[b];cl[ka]-=cn[b]
                for j in range(st[b],st[b+1]):p[pos[j]]=na
    return best,bt,bp
def show(s,p):
    o='';c=0
    for x,y in zip(s,p):
        if y==26:o+=' '
        else:o+=chr(97+y).upper() if x>=100 else chr(97+y)
    return o.strip()
FR=None
def freq():
    m=np.exp(L5[26,26,26,26])*0;import json
    return np.load('F1.npy')
def work(a):
    h,t,sd,it=a;global LM
    try:LM
    except NameError:LM=np.array(L5)
    s=segs(t);U=sorted(set(s[s>=100]));sy=np.array([U.index(x) if x>=100 else -1 for x in s]);m=len(U)
    pos=np.concatenate([np.flatnonzero(sy==x) for x in range(m)]);st=np.concatenate([[0],np.cumsum([(sy==x).sum() for x in range(m)])])
    F=np.load('F1.npy');b,bt,p=sa(s,sy,pos,st,m,LM,F,it,sd,.35,6.,np.full(m,-1))
    return h,b,show(s,p),{int(u)-100:chr(97+p[pos[st[i]]]) for i,u in enumerate(U)}
def load(f):
    B=[]
    for b in re.split(r'\n(?=#)',open(f,encoding='utf8').read()):
        h,_,t=b.strip().partition('\n')
        if re.search(r'\d',t):B.append((h,t))
    return B
def run(B,n=12,it=400000,w=5):
    R={}
    with cf.ProcessPoolExecutor(w) as ex:
        for h,b,x,k in ex.map(work,[(h,t,sd,it) for h,t in B for sd in range(n)]):R.setdefault(h,[]).append((b,x,k))
    return R
if __name__=='__main__':
    B=[x for f in sys.argv[1:] for x in load(f)];R=run(B,16,int(os.environ.get("IT",1200000)),10)
    for h,t in B:
        r=sorted(R[h],key=lambda x:-x[0]);print('\n'+h,'| tops',' '.join(f'{x[0]:.0f}' for x in r[:6]));print('  ',r[0][1][:700])
