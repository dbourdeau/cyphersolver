import re,sys,numpy as np,itertools
from numba import njit
Q=np.load('quad.npy').astype(np.float64);A='abcdefghijklmnñopqrstuvwxyz';IX={c:i for i,c in enumerate(A)}
s=[]
for f in('pg1.txt','pg2.txt'):
  for m in re.finditer(r'\d\d|[a-zA-Z]+',open(f,encoding='utf8').read().split('\n',1)[1].replace('ó','o')):
    w=m[0]
    if w.isdigit(): s.append(100+int(w))
    else: s+=[IX[c] for c in w.lower()]
s=np.array(s);n=len(s);print(n,sum(s>=100),len(set(s[s>=100])))
def show(p): return ''.join(A[p[i]].upper() if s[i]>=100 else A[p[i]] for i in range(n))
# structured: rings
@njit
def score(p,Q):
  t=0.
  for i in range(len(p)-3): t+=Q[p[i],p[i+1],p[i+2],p[i+3]]
  return t
res=[]
alphs={'26':'abcdefghijklmnopqrstuvwxyz','27':A,'25':'abcdefghijlmnopqrstuvwxyz','28':'abcdefghijklmnñopqrstuvwxyz','25b':'abcdefghijklmnopqrstuvxyz','24':'abcdefghijlmnopqrstuvxyz'}
rng=np.random.default_rng(0)
for an,al in alphs.items():
 L=len(al);T=np.array([IX[c] for c in al])
 for z in(0,1):
  for d in(1,-1):
   v=np.where(s>=100,s-100,-1);v=np.where((v==0)&(z==1),100,v)
   r=np.where(v>=0,(v-z)//L,-1);nr=r.max()+1
   def ap(o):
     p=s.copy();k=v>=0;p[k]=T[(d*(v[k]-z)+np.array(o)[r[k]])%L];return p
   b=(-1e9,)
   for _ in range(25):
     o=list(rng.integers(0,L,nr));c=score(ap(o),Q)
     while 1:
       g=False
       for i,j in itertools.combinations(range(nr),2):
         bb=(c,o)
         for x in range(L):
           for y in range(L):
             q=o[:];q[i]=x;q[j]=y;w=score(ap(q),Q)
             if w>bb[0]+1e-9:bb=(w,q)
         if bb[0]>c:c,o=bb;g=True
       if not g:break
     if c>b[0]:b=(c,o)
   res.append((b[0]/n,an,z,d,show(ap(b[1]))))
res.sort(key=lambda x:-x[0])
for x in res[:4]:print(round(x[0],3),x[1:])
fr=np.array([12.5,1.4,4.7,5.8,13.7,.7,1,.7,6.2,.4,.01,5,3.1,6.7,.3,8.7,2.5,.9,6.9,8,4.6,3.9,.9,.01,.2,.9,.5]);fr/=fr.sum()
@njit
def ann(s,sy,Q,fr,it,seed,W,T0):
  np.random.seed(seed);n=len(s);m=sy.max()+1;cf=np.cumsum(fr);k=np.array([np.searchsorted(cf,np.random.random()) for _ in range(m)]);k=np.minimum(k,26)
  cn=np.zeros(m)
  for x in sy:
    if x>=0:cn[x]+=1
  N=cn.sum();p=s.copy()
  for i in range(n):
    if sy[i]>=0:p[i]=k[sy[i]]
  def _(p):return 0
  occ=[np.array([i for i in range(n) if sy[i]==x]) for x in range(m)]
  cl=np.zeros(27)
  for x in range(m):cl[k[x]]+=cn[x]
  tot=score(p,Q)
  for l in range(27):tot-=W*(cl[l]-N*fr[l])**2/(N*fr[l]+1)
  best=tot;bp=p.copy();bk=k.copy()
  for t in range(it):
    T=T0*(1-t/it)+.15;a=np.random.randint(m);b=-1;ka=k[a]
    if np.random.random()<.3:
      b=np.random.randint(m);na=k[b];nb=ka
    else: na=min(26,np.searchsorted(cf,np.random.random()));nb=0
    if na==ka:continue
    # delta via marked quads
    d=0.
    st=np.zeros(n,np.bool_)
    for i in occ[a]:
      for j in range(max(0,i-3),min(n-4,i)+1):st[j]=True
    if b>=0:
      for i in occ[b]:
        for j in range(max(0,i-3),min(n-4,i)+1):st[j]=True
    for j in range(n-3):
      if st[j]:d-=Q[p[j],p[j+1],p[j+2],p[j+3]]
    for i in occ[a]:p[i]=na
    if b>=0:
      for i in occ[b]:p[i]=nb
    for j in range(n-3):
      if st[j]:d+=Q[p[j],p[j+1],p[j+2],p[j+3]]
    for l in(ka,na):d+=W*(cl[l]-N*fr[l])**2/(N*fr[l]+1)
    ca=cn[a]-(cn[b] if b>=0 else 0);cl[ka]-=ca;cl[na]+=ca
    for l in(ka,na):d-=W*(cl[l]-N*fr[l])**2/(N*fr[l]+1)
    if d>=0 or np.random.random()<np.exp(d/T):
      tot+=d;k[a]=na
      if b>=0:k[b]=nb
      if tot>best:best=tot;bp=p.copy();bk=k.copy()
    else:
      cl[ka]+=ca;cl[na]-=ca
      for i in occ[a]:p[i]=ka
      if b>=0:
        for i in occ[b]:p[i]=na
  return best,bp,bk
U=sorted(set(s[s>=100]));sy=np.array([U.index(x) if x>=100 else -1 for x in s])
R=[]
for sd in range(24):
  b,p,k=ann(s,sy,Q,fr,1500000,sd,.5,4.);R.append((b,sd,show(p),' '.join('%02d%s'%(u-100,A[c]) for u,c in zip(U,k))))
R.sort(key=lambda x:-x[0])
for x in R[:4]:print(round(x[0],1),x[1],x[2],'\n  ',x[3])
