"""Same test as hackness.py with an Old English 4-gram model from Beowulf (Gutenberg 9701, lines 438-~4500).
usage: hackness_oe.py beowulf.txt [n_controls]"""
import sys,random,itertools,re,unicodedata,math
from collections import Counter
raw=open(sys.argv[1],encoding='utf-8').read().split('\n')
end=next((i for i,l in enumerate(raw) if 'GLOSSARY' in l.upper() and i>1500),5000)
t='\n'.join(raw[437:end]).lower()
t=t.replace('æ','a').replace('ǣ','a').replace('ǽ','a').replace('œ','o')
t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
t=re.sub(r'[^a-zþð]','',t.replace('ð','þ')).replace('j','i').replace('v','u')
print('OE letters',len(t),t[:60])
A='abcdefghiklmnopqrstuwxyzþ'
c4=Counter(t[i:i+4] for i in range(len(t)));c3=Counter(t[i:i+3] for i in range(len(t)));c2=Counter(t[i:i+2] for i in range(len(t)));c1=Counter(t)
from functools import lru_cache
@lru_cache(None)
def lp(g):
    p1=(c1[g[3]]+.5)/(len(t)+13); p2=(c2[g[2:]]+5*p1)/(c1[g[2]]+5)
    p3=(c3[g[1:]]+5*p2)/(c2[g[1:3]]+5); return math.log((c4[g]+5*p3)/(c3[g[:3]]+5))
sc=lambda s:sum(lp(s[i:i+4]) for i in range(len(s)-3))/(len(s)-3)
L=["B4 A5 B2 E4 A2","A5 D1 A2 B4 A2 B3 E4 B2","D4 A5 A2 B4 A3 F4 C4 A4","C4 D3 B4 A3 C2 A4"]
if 'haigh' in sys.argv:  # Haigh's 1858 plate: read here from the engraving; the ring and cross-strokes are ignored
    L=["B3 A5 B2 E4 A3","A5 D1 A2 B4 A2 B2 E4","B3 D4 A5 A2 B4 A3 F4 F2","A2 B2 F3 B1 A3 B1 A4"]
seq=[s for l in L for s in l.split()]
ks=[]
for cn,c in {'latin18':'bcdfghklmnpqrstxyz','oe19':'bcdfghlmnprstxyzþwk','oe18':'bcdfghklmnprstxyþw','runic':'fþrcgwhnipxstbmlnd'}.items():
    for size in (4,5):
        g=[c[i:i+size].ljust(size,'?') for i in range(0,len(c),size)]
        if len(g)>5: continue
        g+=['?'*size]*(5-len(g))
        for p in itertools.permutations(range(5)):
            for rev in (0,1):
                k={ty+str(n+1):(g[gi][::-1] if rev else g[gi])[n] for ty,gi in zip('BCDEF',p) for n in range(size)}
                if any(s[0]!='A' and k.get(s,'?')=='?' for s in seq): continue
                for v in ('aeiou','uoiea','aouei'):
                    ks.append(((cn,size,p,rev,v),dict(k,**{'A%d'%(i+1):v[i] for i in range(5)})))
print('keys',len(ks))
def best(q): return max((sc(''.join(k[s] for s in q)),''.join(k[s] for s in q),m) for m,k in ks)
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
    return [q,q[::-1],[s for i,l in enumerate(W) for s in (l if i%2 else l[::-1])],[s for i,l in enumerate(W) for s in (l[::-1] if i%2 else l)],
     [s for l in W for s in l[::-1]],[s for l in W[::-1] for s in l]]
m=max(best(q) for q in orders(seq)); print(m)
random.seed(2);N=int(sys.argv[2]) if len(sys.argv)>2 else 200;c=[]
for i in range(N):
    q=shuf(seq);c.append(max(best(x)[0] for x in orders(q)))
c.sort();print('controls (best of 6 orders) n=%d median %.3f 95%% %.3f real %.3f p=%.3f'%(N,c[N//2],c[int(.95*N)],m[0],(1+sum(x>=m[0] for x in c))/(N+1)))
