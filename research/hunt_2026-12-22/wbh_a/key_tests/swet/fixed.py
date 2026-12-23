# direct test: the order of the indicated code at the indicated size, groups lost at the head padded in front
import sys; sys.argv=[sys.argv[0]]
from tail import *
def run2(name,code,size):
    g=D[name][0]; a=arr(seq(g)); res=[]
    if code not in O: print(name,'code',code,'not in bank'); return
    for lead in range(0,max(1,size-len(a))+1,2):
        b=np.r_[-np.ones(lead,int),a][:size]; b=np.r_[b,-np.ones(size-len(b),int)]
        m=kmean(dinomes(b,code,size)); res.append((m if m is not None else -9,lead))
    R=max(res); rng=random.Random(4); mx=[]
    for _ in range(199):
        s=arr(seq(shuf(g,rng))); v=[]
        for lead in range(0,max(1,size-len(a))+1,2):
            b=np.r_[-np.ones(lead,int),s][:size]; b=np.r_[b,-np.ones(size-len(b),int)]
            m=kmean(dinomes(b,code,size)); v.append(m if m is not None else -9)
        mx.append(max(v))
    b=np.r_[-np.ones(R[1],int),a][:size]; b=np.r_[b,-np.ones(size-len(b),int)]
    print(f'{name}: code {code} size {size}, {len(a)} digits received, best lead {R[1]}: {R[0]:.3f}; shuffles max {max(mx):.3f} ||',text(dinomes(b,code,size),KEY)[:120],flush=True)
for n,c,s in [('23b','038',754),('324','091',500),('12789','091',998),('369','050',898)]: run2(n,c,s)
