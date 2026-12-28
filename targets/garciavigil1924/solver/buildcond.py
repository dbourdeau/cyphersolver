import math, sys
from array import array
order=int(sys.argv[1]) if len(sys.argv)>1 else 4
x=[ord(c)-97 for c in open('es_clean.txt').read()]
T=len(x)
def counts(n):
    c={}
    for i in range(T-n+1):
        k=tuple(x[i:i+n]); c[k]=c.get(k,0)+1
    return c
C=[None]+[counts(n) for n in range(1,order+1)]
ctx=[None]+[{} for _ in range(order)]
for n in range(2,order+1):
    for k,v in C[n].items(): ctx[n][k[:-1]]=ctx[n].get(k[:-1],0)+v
K=3.0
import itertools
def prob(seq):
    p=(C[1].get(seq[-1:],0)+1)/(T+26)
    for n in range(2,len(seq)+1):
        h=seq[-n:-1]; tot=ctx[n].get(h,0)
        p=(C[n].get(seq[-n:],0)+K*p)/(tot+K)
    return p
N=26**order; out=array('f',[0.0]*N)
for idx,seq in enumerate(itertools.product(range(26),repeat=order)):
    out[idx]=math.log(prob(seq))
open(f'es{order}i.bin','wb').write(out.tobytes())
def sc(t):
    y=[ord(c)-97 for c in t]; s=[]
    for i in range(len(y)-order+1):
        j=0
        for v in y[i:i+order]: j=j*26+v
        s.append(out[j])
    return sum(s)/len(s)
print('true',sc(open('runs/plant1.plain').read().strip()[:600]),'spag',sc('deslesesseesllalasdaalsellaslalesdesalasseleeeles'),'rrr',sc('r'*40),'eee',sc('e'*40))
