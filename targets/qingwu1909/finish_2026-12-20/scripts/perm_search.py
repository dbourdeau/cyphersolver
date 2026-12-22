"""Search for global relabelling of tens (column) and units (row) digits that makes CTC order concordant with
Wu position order within each Wu page.  Usage: perm_search.py [null_seed]"""
import csv, random, sys, os, itertools
sys.path.insert(0, os.path.dirname(__file__))
from common import BASE
rows=list(csv.DictReader(open(os.path.join(BASE,'structure','pool.tsv'),encoding='utf8'),delimiter='\t'))
STRONG=('K1A','K3-M','K4','Y8','Y10','K2-I')
pts={}
for r in rows:
    s=r['sources'].split(',')
    if r['ctc']=='-': continue
    if any(x in STRONG for x in s) or ('K1B' in s and 'Yfk' in s):
        pts.setdefault(r['code'],[]).append(int(r['ctc']))
data=[(c,v[0]) for c,v in pts.items() if len(v)==1]
pages={}
for c,ctc in data: pages.setdefault(c[:2],[]).append((int(c[2]),int(c[3]),ctc))
seed = int(sys.argv[1]) if len(sys.argv)>1 and not sys.argv[1].startswith('plant') else None
if len(sys.argv)>1 and sys.argv[1].startswith('plant'):
    prnd=random.Random(int(sys.argv[1][5:])); sg=list(range(10)); tg=list(range(10)); prnd.shuffle(sg); prnd.shuffle(tg)
    inv_s={v:k for k,v in enumerate(sg)}; inv_t={v:k for k,v in enumerate(tg)}
    for p in pages:
        l=sorted(pages[p],key=lambda x:x[2]); pos=sorted(prnd.sample(range(100),len(l)))
        new=[]
        for (a,b,c),q in zip(l,pos):
            t,u=q//10,q%10; t2,u2=inv_s[t],inv_t[u]
            if prnd.random()<0.1:
                if prnd.random()<0.5: t2=prnd.randrange(10)
                else: u2=prnd.randrange(10)
            new.append((t2,u2,c))
        pages[p]=new
    print('planted',sg,tg)
if seed is not None:
    rnd=random.Random(seed)
    for p in pages:
        cs=[x[2] for x in pages[p]]; rnd.shuffle(cs)
        pages[p]=[(a,b,c) for (a,b,_),c in zip(pages[p],cs)]
pairs=[]
for p,l in pages.items():
    for (t1,u1,c1),(t2,u2,c2) in itertools.combinations(l,2):
        if c1!=c2: pairs.append((t1,u1,t2,u2,1 if c1<c2 else -1))
def score(s,t):
    tot=0
    for t1,u1,t2,u2,sg in pairs:
        a=s[t1]*10+t[u1]; b=s[t2]*10+t[u2]
        if a!=b: tot+= sg if a<b else -sg
    return tot
ident=list(range(10))
best=None
rnd=random.Random(1)
for restart in range(8):
    s=ident[:]; t=ident[:]; rnd.shuffle(s); rnd.shuffle(t)
    cur=score(s,t); T=5.0
    for it in range(6000):
        which=rnd.random()<0.5
        v=s if which else t
        i,j=rnd.sample(range(10),2); v[i],v[j]=v[j],v[i]
        new=score(s,t)
        if new>=cur or rnd.random()<pow(2.718,(new-cur)/T): cur=new
        else: v[i],v[j]=v[j],v[i]
        T=max(0.05,T*0.999)
    if best is None or cur>best[0]: best=(cur,s[:],t[:])
print('points',len(data),'pages',len(pages),'pairs',len(pairs))
print('identity score',score(ident,ident))
print('best',best)
