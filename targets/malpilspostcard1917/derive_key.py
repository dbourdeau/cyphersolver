"""Key from the ink text alone (pencil letters ignored): hill-climb over sets of reciprocal letter swaps.

    python derive_key.py lv_50k.txt        prints the lines kept in work/derive.out

lv_50k.txt is the Latvian word list of hermitdave/FrequencyWords (2018), address and hash in sources.tsv; it is not
copied here. Words with a torn sign and the lone d are left out. Standard library only, about ten seconds."""
import sys,random,math,unicodedata,re
from collections import Counter
from itertools import combinations
import pathlib
ROWS=[l.split("\t")[1] for l in (pathlib.Path(__file__).resolve().parent/"transcription.txt").read_text(encoding="utf-8").splitlines() if l and l[0]!="#"]
CT=["".join(w.split()) for r in ROWS for w in r.split(" / ")]
CT=[w for w in CT if "?" not in w and w!="d"]
def norm(w):
    w=w.lower().replace('ie','ee'); return ''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c))
C=Counter(); H=Counter()
for l in open(sys.argv[1],encoding='utf8'):
    w,n=l.split()[:2]; w=norm(w); n=int(n)
    if not re.fullmatch('[a-z]+',w): continue
    f=math.sqrt(n); s='^^^'+w+'$'
    for i in range(3,len(s)):
        for k in range(4): C[s[i-k:i+1]]+=f; H[s[i-k:i]]+=f
def lp(h,c):
    p=1/27
    for k in range(4):
        g=h[len(h)-k:] if k else ''
        p=(C[g+c]+5*p)/(H[g]+5)
    return math.log(p)
memo={}
def ws(w):
    if w not in memo:
        s='^^^'+w+'$'; memo[w]=sum(lp(s[i-3:i],s[i]) for i in range(3,len(s)))
    return memo[w]
AB='abcdefghijklmnopqrstuvwxyz'
def score(ct,m): return sum(ws(''.join(m.get(c,c) for c in w)) for w in ct)/sum(len(w)+1 for w in ct)
def climb(ct,rs=12,seed=0):
    R=random.Random(seed); best=(-9,{})
    used=sorted(set(''.join(ct))); P=[(a,b) for a,b in combinations(AB,2) if a in used or b in used]
    for r in range(rs):
        m={}
        for _ in range(R.randint(0,5)):
            a,b=R.choice(P)
            if a not in m and b not in m: m[a]=b;m[b]=a
        s=score(ct,m); go=True
        while go:
            go=False; top=(s+1e-9,None)
            for a,b in P:
                n=dict(m)
                if n.get(a)==b: n.pop(a);n.pop(b)
                else:
                    for x in (a,b):
                        if x in n: n.pop(n.pop(x))
                    n[a]=b;n[b]=a
                t=score(ct,n)
                if t>top[0]: top=(t,n)
            if top[1] is not None: s,m=top; go=True
        if s>best[0]: best=(s,m)
    return best
K=dict(zip('agedirlo','gaderiol'))
show=lambda ct,m:' '.join(''.join(m.get(c,c) for c in w) for w in ct)
pairs=lambda m:' '.join(sorted({''.join(sorted((a,b))) for a,b in m.items()}))
print('no key   %.3f'%score(CT,{})); print('our key  %.3f'%score(CT,K),show(CT,K))
s,m=climb(CT,20); print('search   %.3f'%s,pairs(m),'|',show(CT,m))
R=random.Random(1); L=[]
for i in range(20):
    t=list(''.join(CT)); R.shuffle(t); it=iter(t); x=[''.join(next(it) for _ in w) for w in CT]; L.append(climb(x,6,i)[0])
print('shuffled, best of 20 %.3f mean %.3f'%(max(L),sum(L)/20))
# exhaustive: every set of four disjoint swaps among the letters a e i o u d g l r t k s
S='adegilorstuk'; res=[]
def rec(left,m,k):
    if k==0: res.append((score(CT,m),pairs(m))); return
    for i,a in enumerate(left):
        for b in left[i+1:]:
            n=dict(m);n[a]=b;n[b]=a; rec([c for c in left[i+1:] if c!=b],n,k-1)
rec(list(S),{},4); res.sort(reverse=True); print(len(res),'four-swap keys; top:',res[:3])
