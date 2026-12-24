import re,sys,random,itertools
import numpy as np
Q=np.load('quad.npy');A='abcdefghijklmnñopqrstuvwxyz';IX={c:i for i,c in enumerate(A)}
AL='abcdefghijklmnopqrstuvwxyz'
def dec(v,off):  # v 0..99, 00=100
  n=v or 100;r=(n-1)//26;b=r*26+1
  return AL[(n-b-off[r])%26]
def segs(t):
  out=[]
  for m in re.finditer(r'\d\d|[a-zñáéíóú]+',t.lower()):
    w=m.group()
    if w[0].isdigit(): out.append(int(w))
    else:
      for c in w.translate(str.maketrans('áéíóú','aeiou')): out.append(c)
  return out
def run(t,al=26):
  s=segs(t);n=len(s)
  M=np.zeros((4,26,n),int) # letters per ring/off
  ring=np.array([-1 if isinstance(x,str) else ((x or 100)-1)//26 for x in s])
  pos=np.array([IX[x] if isinstance(x,str) else 0 for x in s])
  for o in range(26):
    for j,x in enumerate(s):
      if ring[j]>=0:M[ring[j],o,j]=IX[AL[((x or 100)-1-26*ring[j]-o)%26]]
  def sc(off):
    p=pos.copy()
    for r in range(4):
      m=ring==r;p[m]=M[r,off[r]][m]
    return Q[p[:-3],p[1:-2],p[2:-1],p[3:]].mean(),p
  best=(-99,)
  rng=random.Random(1);R={}
  for k in range(60):
    off=[rng.randrange(26) for _ in range(4)];cur=sc(off)[0]
    while 1:
      ch=False
      for a,b in itertools.combinations(range(4),2):
        bb=(cur,off)
        for x in range(26):
          for y in range(26):
            o=off[:];o[a]=x;o[b]=y;v=sc(o)[0]
            if v>bb[0]+1e-9:bb=(v,o)
        if bb[0]>cur:cur,off=bb;ch=True
      if not ch:break
    R[tuple(off)]=cur
    if sum(abs(v-max(R.values()))<1e-9 for v in R.values()) and k>=5:break
  T=sorted(R.items(),key=lambda x:-x[1])
  o=T[0][0];first=[(r*26+1+o[r]) for r in range(4)]
  return T[0][1],first,''.join(A[i] for i in sc(list(o))[1]),[(round(v,2),k) for k,v in T[1:3]]
def show(t,off_a):
  off=[off_a[r]-(r*26+1) for r in range(4)];out=''
  for m in re.finditer(r'\d\d|[^\d]+',t):
    w=m.group();out+= dec(int(w),off).upper() if w.isdigit() else re.sub(r'[.]+','',w)
  return re.sub(r'\s+',' ',out)
if __name__=='__main__':
  for f in sys.argv[1:]:
    for b in open(f,encoding='utf8').read().split('\n#'):
      if not re.search(r'\d\d',b):continue
      h,_,t=b.partition('\n');r=run(t);print('#',h,round(r[0],3),r[1],r[3]);print(show(t,r[1]),'\n')
