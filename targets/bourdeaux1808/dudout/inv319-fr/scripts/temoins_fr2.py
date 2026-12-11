import sys,re,random,collections,math
sys.path.insert(0,'scripts')
from temoins_fr import key,lire,clair,aleatoire,nv
# temoins_fr2.py SEED N
# Statistiques de structure sur un sous-ensemble comparable réel/témoin : codes vus >=2 fois avec TOUJOURS la même valeur
# (pseudo-confiance), valeurs de mots (hors syllabes internes et mots-outils).
#  MI  = information mutuelle marque × initiale (bits) ; TAU = tau de Kendall moyen (nombre vs ordre alphabétique) par marque (>=5).
# + témoin 2 : table v0 réelle HIGH+MED, valeurs permutées entre codes (N fois).
def sub(pairs):
    occ=collections.defaultdict(list)
    for c,v in pairs:
        if v and v!='?': occ[c].append(nv(v))
    return {c:L[0] for c,L in occ.items() if len(L)>=2 and len(set(L))==1}
def struct(T):
    E=[]
    for c,v in T.items():
        k=key(v)
        if k: m=re.match(r'(\d+)(.*)',c); E.append((m.group(2) or '0',int(m.group(1)),k))
    if len(E)<5: return 0,0,len(E)
    n=len(E); pm=collections.Counter(e[0] for e in E); pl=collections.Counter(e[2][0] for e in E); pj=collections.Counter((e[0],e[2][0]) for e in E)
    mi=sum(c/n*math.log2((c/n)/(pm[a]/n*pl[b]/n)) for (a,b),c in pj.items())
    by=collections.defaultdict(list)
    for mk,num,k in E: by[mk].append((num,k))
    taus=[]
    for L in by.values():
        if len(L)<5: continue
        conc=disc=0
        for i in range(len(L)):
            for j in range(i+1,len(L)):
                a=(L[i][0]-L[j][0])*((L[i][1]>L[j][1])-(L[i][1]<L[j][1])); conc+=a>0; disc+=a<0
        taus.append((conc-disc)/max(1,conc+disc))
    return mi,(sum(taus)/len(taus) if taus else 0),n
seed,N=int(sys.argv[1]),int(sys.argv[2]); rnd=random.Random(seed)
L=[('alignements/N05-align.tsv','clairs/N05-clair.txt'),('alignements/N09-align.tsv','clairs/N09-clair.txt')]
real=[];data=[]
for a,c in L:
    G,V=lire(a); real+=list(zip(G,V)); data.append((G,clair(c)))
r=struct(sub(real)); print('T1 REEL (codes répétés concordants) MI=%.3f TAU=%.3f n=%d'%r)
S=[struct(sub([p for G,W in data for p in aleatoire(G,W,rnd)])) for _ in range(N)]
for i,nm in ((0,'MI'),(1,'TAU')):
    v=[s[i] for s in S]; print('T1 %d alignements aléatoires %s max=%.3f moy=%.3f reel-max=%+.3f rang=%d/%d (n moyen=%.1f)'%(N,nm,max(v),sum(v)/N,r[i]-max(v),sum(x>=r[i] for x in v),N,sum(s[2] for s in S)/N))
T={}
for l in open('TABLE-FR-v0.tsv',encoding='utf-8'):
    q=l.rstrip('\n').split('\t')
    if q[0]!='code' and q[2] in('HIGH','MED'): T[q[0]]=q[1]
r=struct(T); print('T2 REEL table v0 HIGH+MED MI=%.3f TAU=%.3f n=%d'%r)
codes=list(T); vals=list(T.values()); S=[]
for _ in range(N): rnd.shuffle(vals); S.append(struct(dict(zip(codes,vals))))
for i,nm in ((0,'MI'),(1,'TAU')):
    v=[s[i] for s in S]; print('T2 %d permutations %s max=%.3f moy=%.3f reel-max=%+.3f rang=%d/%d'%(N,nm,max(v),sum(v)/N,r[i]-max(v),sum(x>=r[i] for x in v),N))
