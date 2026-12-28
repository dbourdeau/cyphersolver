import sys,numpy as np,re,collections,random
def load(fn,marks=False):
    L=collections.OrderedDict()
    for r in open(fn,encoding='utf8'):
        r=r.rstrip('\n').split('\t')
        if len(r)<2 or not re.match(r'\d+\.\d+',r[0]): continue
        i=int(r[0].split('.')[0]);s=[x.strip() for x in r[1].split('+')]
        if not marks: s=[x.split('/')[0] for x in s]
        L.setdefault(i,[]);L[i]+=[x for x in s if x and x!='?']
    return list(L.values())
def stats(L):
    f=[x for l in L for x in l];o={}
    for k in (2,3,4):
        c=collections.Counter(tuple(l[i:i+k]) for l in L for i in range(len(l)-k+1));o[f'rep{k}']=sum(v-1 for v in c.values() if v>1)
    o['dbl']=sum(a==b for l in L for a,b in zip(l,l[1:]))
    o['gap2']=sum(a==b for l in L for a,b in zip(l,l[2:]))
    b=collections.Counter((a,b) for l in L for a,b in zip(l,l[1:]));u=collections.Counter(a for l in L for a in l[:-1]);n=sum(b.values())
    o['H2']=-sum(v/n*np.log2(v/u[a]) for (a,_),v in b.items());return o
def shuf(L,rng):
    f=[x for l in L for x in l];rng.shuffle(f);it=iter(f);return [[next(it) for _ in l] for l in L]
def test(L,N=1000,seed=1,show=True):
    rng=random.Random(seed);A=stats(L);Z=[stats(shuf(L,rng)) for _ in range(N)];r={}
    for k in A:
        z=np.array([q[k] for q in Z]);r[k]=(round(A[k],2),round(z.mean(),2),round((A[k]-z.mean())/(z.std()+1e-9),1))
    if show: print({k:v for k,v in r.items()})
    return r
if __name__=='__main__':
    for fn in sys.argv[1:]:
        for m in (False,True):
            L=load(fn,m);f=[x for l in L for x in l];c=collections.Counter(f);print(fn[-24:],'marks' if m else 'base',len(f),'signs',len(c),'types',sum(v==1 for v in c.values()),'once');test(L)
