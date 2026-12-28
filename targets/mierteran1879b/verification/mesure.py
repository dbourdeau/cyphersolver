import sys,random,re,json
from collections import Counter,defaultdict
W=sys.argv[1]
def load(n):
    P=[]
    for l in open(f'{W}/passages_t{n}.txt'):
        if l[0]=='#': continue
        g,c=l.strip().split(' | '); g=g.split()
        if c=='-': continue
        assert len(g)==len(c),(g,c)
        P.append([(a,b) for a,b in zip(g,c) if '?' not in a])
    return P
def norm(v):
    v=v.strip().lower().replace('ñ','n')
    return 'L' if v=='ll' else v
def ext(f):
    K={}
    for l in open(f):
        if l[0]=='#': continue
        x=l.rstrip('\n').split('\t')
        if re.fullmatch(r'\d+',x[0]) and len(x)>1 and x[1].strip(): K[x[0]]=norm(x[1])
    return K
def score(K,T): return sum(K.get(a)==b for a,b in T)/len(T)
def ctrl(K,T):
    r=random.Random(9926); k=list(K); v=list(K.values()); m=[]
    for _ in range(200):
        r.shuffle(v); m.append(score(dict(zip(k,v)),T))
    return max(m)
def rep(tag,K,T):
    s=score(K,T); c=ctrl(K,T); cov=[(a,b) for a,b in T if a in K]
    ok=s>=.85 and s-c>=.30
    print(f'{tag}: strict {sum(K.get(a)==b for a,b in T)}/{len(T)}={s:.3f}  temoin max {c:.3f}  ecart {s-c:.3f}  couverts {len(cov)} exactitude {score(K,cov) if cov else 0:.3f}  -> {"ATTEINT" if ok else "NON ATTEINT"}')
D={n:load(n) for n in (1,2,3)}
print('M1 interne')
for n,P in D.items():
    N=sum(map(len,P)); best=min(range(1,len(P)),key=lambda i:abs(sum(map(len,P[:i]))-N/2))
    A=sum(P[:best],[]);B=sum(P[best:],[]); d=defaultdict(Counter)
    for a,b in A: d[a][b]+=1
    rep(f'T{n} app {len(A)} test {len(B)}',{a:c.most_common(1)[0][0] for a,c in d.items()},B)
print('M2 cles publiees')
E={'mierteran1879':'targets_mierteran1879_key.tsv','trevino1879':'targets_trevino1879_key.tsv','pacheco1879':'targets_pacheco1879_key.tsv'}
for e,f in E.items():
    K=ext(f'{W}/publie/{f}')
    for n,P in D.items():
        T=sum(P,[]); rep(f'{e} ({len(K)} valeurs) sur T{n}',K,T)
        if {'mierteran1879':1,'trevino1879':2,'pacheco1879':3}[e]==n:
            print('   contredits:',dict(Counter(f'{a}:{K[a]}/{b}' for a,b in T if a in K and K[a]!=b)))
            print('   absents:',dict(Counter(f'{a}/{b}' for a,b in T if a not in K)))
