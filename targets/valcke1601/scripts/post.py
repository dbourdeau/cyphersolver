"""Structured prior + posterior. python post.py wlm.pkl RUN width NC [prior strength]
Low numbers without a letter prefer the letters still missing (d f g h q x z); rows r s t v predict 41=ta 51=ro 60=su 38=ve ..."""
import sys,math,collections
from wbeam import *
MISS='dfghqxz'
def tables(NC,ps):
    T={k:dict(v) for k,v in table.T.items()}
    for n,v,c in (('41','ta',1.),('51','ro',1.5),('60','su',1.5),('35','re',2.5),('39','ra',2.5),('45','ri',1.)): T.setdefault(n,{})[v]=min(T.get(n,{}).get(v,9),c*ps)
    T['44']={'leroi':.7,'roi':.7,'qui':2.5,'que':3.}; T['60']={'ha':.7,'a':1.2,'su':1.5*ps}; T['36']={'se':.5,'ce':1.2,'re':1.2,'pe':1.2}; T['51']={'ge':.4,'ie':1.,'ro':1.5*ps}
    for n in('6','22'): T[n]={x:2.4 for x in MISS}
    return T
if __name__=='__main__':
    L=W(sys.argv[1]); NC=float(sys.argv[4]); ps=float(sys.argv[5]) if len(sys.argv)>5 else 1.
    T=tables(NC,ps); r=search(L,*R[sys.argv[2]],int(sys.argv[3]),NC,T,inventory())
    b=r[0][0]; Z=sum(math.exp(z-b) for z,_,_ in r); c=collections.Counter()
    for z,k,_ in r:
        for w in set(k.split()): c[w]+=math.exp(z-b)/Z
    print('word shares',' '.join(f'{w}:{p:.2f}' for w,p in c.most_common(22)))
    for z,k,asg in r[:22]: print(round(z,1),'%.3f'%(math.exp(z-b)/Z),k,'|',' '.join(n+'='+'/'.join(v) for n,v in asg))
