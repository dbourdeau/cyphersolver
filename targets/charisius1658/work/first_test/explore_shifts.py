# Exploratory, after the measurement; NOT part of the protocol. Hypothesis: 1,2,3,30-37 are indices, 4-27 the 24 letters, rows = shifted alphabets.
import sys,random,itertools,os
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import measure as M
IDX=[1,2,3]+list(range(30,38))
def prep(runs):
    p=[];r=None
    for q in runs:
        o=[]
        for n in q:
            if n in IDX: r=IDX.index(n)
            elif 4<=n<=27: o.append((r if r is not None else 0,n-4))
            else: o.append(None)
        p.append(o)
    return p
for name,al in (('W no J,V','abcdefghiklmnopqrstuwxyz'),('OE no J,V,W','abcdefghiklmnopqrstuxyz~')):
    al=al.replace('w','u')  # folded as the corpus
    def sc(p,k):
        s=n=0
        for o in p:
            x=[None if c is None else al[(k[c[0]][1]*c[1]+k[c[0]][0])%24] for c in o]
            for i in range(len(x)-2):
                t=x[i:i+3]; n+=1
                if None in t: s-=6
                elif '~' in t: s-=4
                else: s+=M.LP[''.join(t)]
        return s/n
    def solve(p,seed,R):
        g=random.Random(seed); best=(-9,None)
        for _ in range(R):
            k=[(g.randrange(24),g.choice((1,-1))) for _ in IDX]; b=sc(p,k); imp=True
            while imp:
                imp=False
                for i in g.sample(range(len(IDX)),len(IDX)):
                    for v in itertools.product(range(24),(1,-1)):
                        k2=k[:i]+[v]+k[i+1:]; s=sc(p,k2)
                        if s>b+1e-9: b,k,imp=s,k2,True
            best=max(best,(b,k))
        return best
    p=prep(M.runs); b,k=solve(p,1,12)
    print(name,'%.3f'%b,dict(zip(IDX,k)))
    print(' / '.join(''.join('.' if c is None else al[(k[c[0]][1]*c[1]+k[c[0]][0])%24] for c in o) for o in p))
    g=random.Random(9); ct=[]
    for d in range(10):
        m=list(range(4,28)); g.shuffle(m)
        ct.append(solve(prep([[n if n in IDX or n>27 else m[n-4] for n in q] for q in M.runs]),d,4)[0])
    print('shuffled-number controls (10, 4 starts each):',' '.join('%.3f'%x for x in ct))
