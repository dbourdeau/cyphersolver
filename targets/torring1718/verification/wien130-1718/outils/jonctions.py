# usage : jonctions.py cle.tsv C1-net C2-net corpus...   (corpus : fichiers de copie ; gloses et clair, sans les nombres)
# score = moyenne du log de probabilite des seuls trigrammes a cheval sur deux nombres voisins, lus pareil dans les deux copies
# et pourvus d'une valeur ; un mot en clair, un nombre inconnu ou un desaccord coupe la suite. Temoins : valeurs permutees entre les nombres.
import sys,os,random,math,re,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from collections import Counter
from commun import *
fc,m1,m2,cs=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4:]
cle={r[0]:norm(r[1]) for r in (l.rstrip('\n').split('\t') for l in open(fc,encoding='utf-8')) if r[0].isdigit() and int(r[0])<723}
cle={k:v for k,v in cle.items() if v}
def suite(f): return [t for v in lire_suite(f).values() for t in v]
a,b=suite(m1),suite(m2); sur=set()
for i,j,n in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks(): sur|=set(range(i,i+n))
txt=''
for c in cs:
    for r,t in lignes(c):
        txt+=''.join(norm(x.split('=')[-1]).replace('?','') for x in re.sub(r'\[[^\]]*\]|[{}]',' ',t).split() if not x.isdigit())
c3,c2=Counter(txt[i:i+3] for i in range(len(txt)-2)),Counter(txt[i:i+2] for i in range(len(txt)-1))
runs,cur=[],[]
for i,t in enumerate(a):
    if i in sur and t in cle: cur.append(t)
    else: runs.append(cur); cur=[]
runs.append(cur); runs=[r for r in runs if len(r)>1]
def score(k):
    s=n=0
    for r in runs:
        w='';o=[]
        for q,x in enumerate(r): w+=k[x]; o+=[q]*len(k[x])
        for i in range(len(w)-2):
            if o[i]!=o[i+2]: s+=math.log((c3[w[i:i+3]]+.1)/(c2[w[i:i+2]]+2.6)); n+=1
    return s/max(n,1),n
v,n=score(cle); ks=sorted(cle,key=int); T=[]; tous=[]
for g in (1,2,3,4,5):
    rnd=random.Random(g); r=[]
    for _ in range(1000):
        vs=[cle[x] for x in ks]; rnd.shuffle(vs); r.append(score(dict(zip(ks,vs)))[0])
    T.append(max(r)); tous+=r
m=sum(tous)/5000; e=(sum((x-m)**2 for x in tous)/5000)**.5
print('corpus',len(txt),'lettres ; nombres dans des suites',sum(map(len,runs)),'; jonctions',sum(len(r)-1 for r in runs))
print(f'score {v:.3f} sur {n} trigrammes ; temoins moyenne {m:.3f} ecart type {e:.3f} (z {(v-m)/e:.1f}) ; meilleur par graine {[round(t,3) for t in T]} ; temoins egaux ou meilleurs {sum(x>=v for x in tous)} sur 5000')
print('REUSSITE' if all(v>t for t in T) and sum(len(r)-1 for r in runs)>=60 else 'ECHEC')
