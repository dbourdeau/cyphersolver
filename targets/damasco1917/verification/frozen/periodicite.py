# Test DESCRIPTIF (pas une mesure) : indice de coïncidence par période et Kasiski. Python pur.
import sys,random
sys.path.insert(0,'/Users/bdudout/Documents/cypher/dechiffrements-europe/clave-damasco-10815')
import damasco as d
from collections import Counter
segs,_=d.parse()
def ic(seq):
    n=len(seq); c=Counter(seq)
    return sum(v*(v-1) for v in c.values())/(n*(n-1)) if n>1 else 0
def ic_period(cols):
    tot=0;n=0
    for col in cols:
        if len(col)>1:
            c=Counter(col); tot+=sum(v*(v-1) for v in c.values()); n+=len(col)*(len(col)-1)
    return tot/n
allv=[v for s in segs for v in s]
print('IC global (p=1) %.4f ; aleatoire 27 symboles = %.4f ; monoalpha espagnol ~ 0.075 (27 lettres : ~0.07)'%(ic(allv),1/27))
print('p | IC seg-restart | IC continu(concat) | IC melange(moy 50)')
rng=random.Random(7)
for p in range(2,13):
    cols=[[] for _ in range(p)]
    for s in segs:
        for i,v in enumerate(s): cols[i%p].append(v)
    a=ic_period(cols)
    cols2=[[] for _ in range(p)]
    for i,v in enumerate(allv): cols2[i%p].append(v)
    b=ic_period(cols2)
    m=0
    for _ in range(50):
        x=allv[:]; rng.shuffle(x); c3=[[] for _ in range(p)]
        for i,v in enumerate(x): c3[i%p].append(v)
        m+=ic_period(c3)
    print('%2d | %.4f | %.4f | %.4f'%(p,a,b,m/50))
# Kasiski : repetitions de >=5 groupes
pos={}  # (seg, offset) pour chaque n-gramme
for L in (8,6,5):
    seen={}
    for si,s in enumerate(segs):
        for o in range(len(s)-L+1):
            g=tuple(s[o:o+L]); seen.setdefault(g,[]).append((si,o))
    reps={g:v for g,v in seen.items() if len(v)>1}
    print('\nRepetitions de %d groupes : %d motifs'%(L,len(reps)))
    for g,v in sorted(reps.items(),key=lambda x:-len(x[1]))[:10]:
        print(' ','-'.join(map(str,g)),'positions (segment,offset) :',v)
# distances globales (concat) pour tous les motifs >=5
offs=[];t=0
for s in segs: offs.append(t); t+=len(s)
ds=[]
seen={}
for si,s in enumerate(segs):
    for o in range(len(s)-4):
        seen.setdefault(tuple(s[o:o+5]),[]).append(offs[si]+o)
for g,v in seen.items():
    for i in range(len(v)):
        for j in range(i+1,len(v)): ds.append(v[j]-v[i])
print('\nDistances globales entre repetitions (>=5 groupes) :',sorted(ds))
fac=Counter()
for x in ds:
    for f in range(2,13):
        if x%f==0: fac[f]+=1
print('Facteurs 2..12 des distances :',dict(sorted(fac.items())))
