# APRES COUP : meme temoin, valeurs melangees entre valeurs de meme longueur
import sys,re,math,random,unicodedata,collections
sys.path.insert(0,__file__.rsplit('/',1)[0])
from compare import load
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalpha() and c.isascii())
K={p[1]:norm(p[2]) for p in (l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf8')) if p[0]=='E'}
cop=load(sys.argv[2]); T=''.join(norm(open(f,encoding='utf8',errors='replace').read()) for f in sys.argv[3:]); print('corpus',len(T))
tri=collections.Counter(T[i:i+3] for i in range(len(T)-2)); bi=collections.Counter(T[i:i+2] for i in range(len(T)-1))
C={}
def lp(t):
    if t not in C: C[t]=math.log(.5/2000) if '#' in t else math.log((tri[t]+.5)/(bi[t[:2]]+13))
    return C[t]
def sc(k,K):
    d=''.join(K.get(g.rstrip('?'),'#') for _,g in cop[k]); return sum(lp(d[i:i+3]) for i in range(len(d)-2))/(len(d)-2)
R=random.Random(1923); ks=list(K); P=[]
import itertools
for _ in range(1000):
    q={}
    for n in {len(K[x]) for x in ks}:
        g=[x for x in ks if len(K[x])==n]; v=[K[x] for x in g]; R.shuffle(v); q.update(zip(g,v))
    P.append(q)
for k in '8.825.1 9.875.2 9.915.1 10.980.1 11.1062.1 11.1064.1 11.1080.1 12.1151.2 12.1182.1 13.1278.2'.split():
    s=sc(k,K); w=[sc(k,q) for q in P]; print(k,len(cop[k]),'groupes score %.3f meilleur temoin %.3f temoins>= %d'%(s,max(w),sum(x>=s for x in w)))
