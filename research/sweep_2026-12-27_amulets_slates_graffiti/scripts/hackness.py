"""Hackness 1b cryptic panel (Sermon 1995, fig. 40.1/table): 27 signs, stroke type + number.
Tests constrained keys (upright strokes = 5 vowels, other five stroke types = consonants in
alphabetical order, up to 4 or 5 each) against the same search on shuffled sign orders.
usage: hackness.py [n_controls]"""
import sys,random,itertools
sys.path.insert(0,'C:/Users/dbour/cypher-wt-oldest')
import numpy as np
from lang import lm
L=["B4 A5 B2 E4 A2","A5 D1 A2 B4 A2 B3 E4 B2","D4 A5 A2 B4 A3 F4 C4 A4","C4 D3 B4 A3 C2 A4"]
if 'haigh' in sys.argv:  # Haigh's 1858 plate: read here from the engraving; the ring and cross-strokes are ignored
    L=["B3 A5 B2 E4 A3","A5 D1 A2 B4 A2 B2 E4","B3 D4 A5 A2 B4 A3 F4 F2","A2 B2 F3 B1 A3 B1 A4"]
seq=[s for l in L for s in l.split()]
N=int(sys.argv[1]) if len(sys.argv)>1 else 200
CONS={'latin18':'bcdfghklmnpqrstxyz','latin17':'bcdfghlmnpqrstxyz','latin16':'bcdfghlmnpqrstxz','latinV19':'bcdfghklmnpqrstvxyz','oe20':'bcdfghklmnpqrstxzTDW','runic':'fTrcgwhnjpxstbmlNd'}
def keys():
    for cn,c in CONS.items():
        c=c.replace('T','t').replace('D','d').replace('W','u').replace('w','u').replace('N','n').replace('j','i')
        for size in (4,5):
            g=[c[i:i+size] for i in range(0,len(c),size)]
            g=[x.ljust(size,'?') for x in g]
            if len(g)>5: continue
            g+=['?'*size]*(5-len(g))
            for p in itertools.permutations(range(5)):
                for rev in (0,1):
                    k={}
                    for t,gi in zip('BCDEF',p):
                        for n in range(size): k[t+str(n+1)]=(g[gi][::-1] if rev else g[gi])[n]
                    yield (cn,size,p,rev),k
VOW=[''.join(p) for p in itertools.permutations('aeiou')]
signs=sorted(set(seq)); ix={s:i for i,s in enumerate(signs)}
K=[];M=[]
for m,k in keys():
    row=[k.get(s,'?') if s[0]!='A' else None for s in signs]
    if '?' in row: continue
    for v in ('aeiou','uoiea','aouei'):
        K.append([v[int(s[1])-1] if s[0]=='A' else r for s,r in zip(signs,row)]); M.append((m,v))
print('keys with every sign defined',len(K))
model=lm.load('la',order=4,spaces=False)
def best(sq):
    b=(-1e9,)
    for m,k in zip(M,K):
        t=''.join(k[ix[s]] for s in sq); s=model.per_char(t)
        if s>b[0]: b=(s,t,m)
    return b
LEN=[len(l.split()) for l in L]
def shuf(q):
    """control text: all signs shuffled, or with 'classes' only within upright strokes and within the other strokes"""
    q=q[:]
    if 'classes' not in sys.argv: random.shuffle(q); return q
    a=[x for x in q if x[0]=='A']; b=[x for x in q if x[0]!='A']; random.shuffle(a); random.shuffle(b)
    return [a.pop() if x[0]=='A' else b.pop() for x in q]
def orders(q):
    """the same six reading orders for the real text and for every control"""
    W=[];i=0
    for n in LEN: W.append(q[i:i+n]); i+=n
    return {'forward':q,'reversed':q[::-1],'boustrophedon RL first':[s for i,l in enumerate(W) for s in (l if i%2 else l[::-1])],
     'boustrophedon LR first':[s for i,l in enumerate(W) for s in (l[::-1] if i%2 else l)],
     'lines RL':[s for l in W for s in l[::-1]],'lines bottom up':[s for l in W[::-1] for s in l]}
res={n:best(q) for n,q in orders(seq).items()}
for n,b in res.items(): print(n,b)
r=max(b[0] for b in res.values())
random.seed(1); c=[]
for i in range(N):
    q=shuf(seq); c.append(max(best(x)[0] for x in orders(q).values()))
c.sort(); print('controls (best of 6 orders) n=%d median %.3f 95%% %.3f max %.3f; real best %.3f p=%.3f'%(N,c[N//2],c[int(N*.95)],c[-1],r,(1+sum(x>=r for x in c))/(N+1)))
