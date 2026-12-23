# usage: python3 -I -B mesure.py key.tsv corpus.txt runs.tsv [préfixe d'id ...]
import sys,re,math,random,unicodedata,collections
key={}
for l in open(sys.argv[1],encoding='utf8'):
    if l[0]!='#':
        a,b,_=l.rstrip('\n').split('\t')
        if b!='?': key[a]=b
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return re.sub('[^a-z]','',s).upper()
T=norm(open(sys.argv[2],encoding='utf8',errors='replace').read())
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
tri=collections.Counter(T[i:i+3] for i in range(len(T)-2)); bi=collections.Counter(T[i:i+2] for i in range(len(T)-1))
def lp(t): return math.log((tri[t]+0.5)/(bi[t[:2]]+13))
FL=math.log(0.5/2000)
runs=[]
for l in open(sys.argv[3],encoding='utf8'):
    if l[0]=='#' or not l.strip(): continue
    f=l.rstrip('\n').split('\t')
    if any(f[0].startswith(p) for p in sys.argv[4:]) or not sys.argv[4:]: runs.append((f[0],f[1].split('-')))
def dec(k,g): return ''.join(k.get(x,'?') for x in g)
def score(k):
    s=n=0
    for _,g in runs:
        t=dec(k,g)
        for i in range(len(t)-2):
            x=t[i:i+3]; s+=FL if '?' in x else lp(x); n+=1
    return s/n,n
g=[x for _,r in runs for x in r]
print('groupes',len(g),'dans la clé',sum(x in key for x in g),'hors clé',sorted({x for x in g if x not in key}))
r,n=score(key); print('score clé %.3f sur %d trigrammes'%(r,n))
cells=collections.defaultdict(list)
for k in key: cells[((int(k[0])-1)//3,k[1])].append(k)
C=sorted(cells); L=[key[cells[c][0]] for c in C]; rnd=random.Random(1922); out=[]
for _ in range(1000):
    P=L[:]; rnd.shuffle(P); out.append(score({k:p for c,p in zip(C,P) for k in cells[c]})[0])
out.sort(); print('témoins 1000 : meilleur %.3f médiane %.3f ; témoins >= clé : %d'%(out[-1],out[500],sum(o>=r for o in out)))
for i,gg in runs: print(i,'-'.join(gg),dec(key,gg),sep='\t')
