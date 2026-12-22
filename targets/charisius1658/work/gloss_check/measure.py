# usage: python3 -I -B measure.py values19.tsv glosses.tsv ; glosses.tsv: code<TAB>gloss<TAB>confidence(sure|probable|illegible)<TAB>place
import sys,re,random
from collections import defaultdict,Counter
def n(w):
    w=w.lower().strip().replace('å','aa').replace('ø','o').replace('æ','e')
    w=re.sub(r'[^a-z]','',w)
    w=re.sub(r'ch|ck|c|q','k',w).replace('gt','kt').replace('dt','d').replace('th','t').replace('dh','d')
    w=w.replace('w','v').replace('u','v').replace('j','i').replace('y','i')
    return re.sub(r'(.)\1+',r'\1',w)
def same(a,b):
    x,y=n(a),n(b)
    if x==y: return True
    # written abbreviation in the gloss (ends with . or :) of at least 4 letters
    return a.strip()[-1:] in '.:' and len(x)>=4 and y.startswith(x)
V={l.split('\t')[1]:l.split('\t')[2] for l in open(sys.argv[1]) if l.strip()}
G=defaultdict(list)
for l in open(sys.argv[2]):
    f=l.rstrip('\n').split('\t')
    if len(f)>=3 and f[0] in V and f[2] in('sure','probable') and f[1].strip(): G[f[0]].append(f[1])
def verdict(c,v):
    if not G[c]: return 'not observed'
    k=sum(same(g,v) for g in G[c]); t=len(G[c])
    return 'confirmed' if 2*k>t else 'undecided' if 2*k==t else 'contradicted'
cnt=Counter()
for c,v in V.items():
    r=verdict(c,v); cnt[r]+=1; print(c,v,r,' | '.join(G[c]),sep='\t')
print(dict(cnt))
cs=list(V); vs=list(V.values()); T=cnt['confirmed']
sc=lambda p:sum(verdict(c,v)=='confirmed' for c,v in zip(cs,p))
random.seed(20261222); N=10000; r=[]
for _ in range(N):
    p=vs[:]; random.shuffle(p); r.append(sc(p))
print('score',T,'permutations max',max(r),'share >=',sum(x>=T for x in r)/N)
print('neighbour witness (values moved one place):',sc(vs[1:]+vs[:1]),sc(vs[-1:]+vs[:-1]))
