# Protocol 2: M1 (key v3 as filed) and M3 (search on one half, measured on the other). usage: measure2.py CLONE LETTER KEYV3
import sys,re,os,random,itertools
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.dirname(H); sys.path.insert(0,P)
import measure as M
def rd(f):
    s=' '.join(re.sub(r'^\S+\s+','',l.strip()) for l in open(f) if l.strip()); R=[];cur=[];codes=[]
    for t in re.findall(r'\{[^}]*\}|\d+(?:\|\d+)*',s):
        n=None if t[0]=='{' else M.num(t)
        if n is None or n>=100:
            if n: codes.append(n)
            if cur: R.append(cur);cur=[]
        else: cur.append(n)
    if cur: R.append(cur)
    return R,codes
runs,codes=rd(sys.argv[2])
ser={};ind={};cw={}
for l in open(sys.argv[3]):
    f=l.rstrip('\n').split('\t')
    if f[0]=='serie': ser[f[1]]=int(f[2])
    elif f[0]=='indic': ind[int(f[1])]=f[2]
    elif f[0]=='code': cw[int(f[1])]=f[2]
AL='abcdefghiklmnopqrstuwxyz'
def dec(runs):
    r='A';o=[]
    for q in runs:
        x=[]
        for n in q:
            if n==34: x.append(0); r='C'
            elif n in ind: r=ind[n]
            else:
                i=n-ser[r]; x.append(i if 0<=i<24 and not(r=='C' and i==0) else None)
        o.append(x)
    return o
def sc(o,al):
    s=n=0
    for x in o:
        y=[None if i is None else al[i] for i in x]
        for i in range(len(y)-2):
            t=y[i:i+3]; n+=1; s+=-6 if None in t else M.LP[M.fold(''.join(t))]
    return s/n if n else -9
def m1():
    o=dec(runs); L=[i for x in o for i in x]; t=sc(o,AL); g=random.Random(1658); c=[sc(o,g.sample(AL,24)) for _ in range(5000)]
    print('M1 letters',len(L),'misses',sum(i is None for i in L),'score %.3f'%t,'control mean %.3f best %.3f >=true %d/5000'%(sum(c)/5000,max(c),sum(v>=t for v in c)))
    print(' / '.join(''.join('?' if i is None else AL[i] for i in x) for x in o))
    k=[c for c in codes if c in cw]; print('codes',len(codes),'types',len(set(codes)),'in v3',len(k),'types',len(set(k)),sorted(set((c,cw[c]) for c in k)))
IDX=[1,2,3]+list(range(30,38)); A3=AL.replace('w','u')
LPi=[[[M.LP[a+b+c] for c in A3] for b in A3] for a in A3]
def prep(R):
    p=[];r=None
    for q in R:
        o=[]
        for n in q:
            if n in IDX: r=IDX.index(n)
            elif 4<=n<=27: o.append((r,n-4) if r is not None else None)
            else: o.append(None)
        p.append(o)
    T=[]
    for o in p:
        for i in range(len(o)-2): T.append(None if None in o[i:i+3] else tuple(o[i:i+3]))
    return T
def s3(T,k):
    s=0
    for t in T:
        if t is None: s-=6; continue
        v=[]
        for r,n in t:
            z=k[r]
            if z is None: break
            v.append((z[1]*n+z[0])%24)
        s+=LPi[v[0]][v[1]][v[2]] if len(v)==3 else -6
    return s/len(T)
OPT=list(itertools.product(range(24),(1,-1)))
def solve(T,seed,R=4):
    use=sorted({r for t in T if t for r,_ in t}); g=random.Random(seed); best=(-9,None)
    by={i:[t for t in T if t and any(r==i for r,_ in t)] for i in use}
    for _ in range(R):
        k=[g.choice(OPT) if i in use else None for i in range(11)]; imp=True
        while imp:
            imp=False
            for i in g.sample(use,len(use)):
                cur=s3(by[i],k); w=None
                for v in OPT:
                    k2=k[:];k2[i]=v; s=s3(by[i],k2)
                    if s>cur+1e-9: cur,w=s,v
                if w: k[i]=w; imp=True
        b=s3(T,k); best=max(best,(b,k),key=lambda z:z[0])
    return best
tot=sum(map(len,runs)); a=0
for cut,q in enumerate(runs):
    a+=len(q)
    if a>=tot/2: break
cut+=1
def one(d):
    R=runs
    if d>=0:
        m=list(range(4,28)); random.Random(1000+d).shuffle(m); R=[[m[n-4] if 4<=n<=27 else n for n in q] for q in runs]
    x,y=prep(R[:cut]),prep(R[cut:]); o=[]
    for u,v in ((x,y),(y,x)):
        b,k=solve(u,d+5); o.append((b,s3(v,k),k))
    return o
if __name__=='__main__':
    m1()
    with Pool(8) as p: r=p.map(one,range(-1,200))
    print('M3 numbers',sum(map(len,runs[:cut])),sum(map(len,runs[cut:])))
    for w,n in ((0,'first->second'),(1,'second->first')):
        t=r[0][w]; c=[z[w][1] for z in r[1:]]
        print(n,'fit %.3f held %.3f'%t[:2],'control held mean %.3f best %.3f >=true %d/200'%(sum(c)/200,max(c),sum(v>=t[1] for v in c)),'control fit best %.3f'%max(z[w][0] for z in r[1:])); print('  ',dict(zip(IDX,t[2])))
