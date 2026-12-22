"""Plants for the code-order question: synthetic code books in which CTC runs keep their order inside moved and spaced
blocks (the structure the NOTES describe).  Known values = the same characters as our real strong set, with
single-digit noise.  Measures leave-one-out bracketing (interp.run) and nearest-neighbour page prediction."""
import csv, os, sys, random, statistics
sys.path.insert(0, os.path.dirname(__file__))
from common import BASE, ctc
import interp
inv,fwd=ctc()
codes=sorted(int(c) for c in fwd)
realchars=[r for r in csv.DictReader(open(os.path.join(BASE,'structure','pool.tsv'),encoding='utf8'),delimiter='\t')]
real_ctc=sorted({int(v) for v in interp.data.values()})
def book(rnd, Lmin, Lmax, gapmax):
    runs=[]; i=0
    while i<len(codes):
        L=rnd.randint(Lmin,Lmax); runs.append(codes[i:i+L]); i+=L
    rnd.shuffle(runs)
    pos=0; wu={}
    for r in runs:
        pos+=rnd.randint(0,gapmax)
        for c in r:
            if pos>9999: break
            wu[c]=pos; pos+=1
    return wu
def noisy(w,rnd,rate):
    s='%04d'%w
    if rnd.random()<rate:
        k=rnd.randrange(4); s=s[:k]+str(rnd.randrange(10))+s[k+1:]
    return s
def nn_page(data):
    items=sorted((v,c) for c,v in data.items()); hit=0
    for i,(v,c) in enumerate(items):
        cand=[x for j,x in enumerate(items) if j!=i]
        best=min(cand,key=lambda x:(abs(x[0]-v),x[0]))
        hit+= best[1][:2]==c[:2]
    return hit/len(items)
print('real: interp',interp.run(interp.data),'nn_page %.3f'%nn_page(interp.data))
for (Lmin,Lmax,gap) in ((3,25,3),(2,8,3),(1,3,2)):
    for rate in (0.0,0.1):
        res=[]
        for s in range(5):
            rnd=random.Random(s); wu=book(rnd,Lmin,Lmax,gap)
            data={}
            for c in real_ctc:
                if c in wu: data[noisy(wu[c],rnd,rate)]=c
            res.append((interp.run(data),nn_page(data)))
        cov=[h/t for (t,h,m,n),_ in res if t]; sz=[m for (t,h,m,n),_ in res if m is not None]; nb=[t for (t,h,m,n),_ in res]
        print(f'plant runs {Lmin}-{Lmax} gap<={gap} noise {rate}: bracketed {statistics.mean(nb):.0f}, coverage {statistics.mean(cov):.2f}, median span {statistics.median(sz)}, nn_page {statistics.mean(x for _,x in res):.2f}')
