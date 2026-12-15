import sys,re,random,collections,unicodedata
# temoins_fr.py SEED N : structure (marque=section, nombres croissants) et cohérence des répétitions,
# alignements réels vs N alignements aléatoires (mots du clair répartis au hasard sur les groupes, ordre conservé).
STOP=set("de la le les et a que qui en l d un une des du au aux se ne est ce n s il on sa son ses leur".split())
def nv(v): return unicodedata.normalize('NFKD',v).encode('ascii','ignore').decode().lower().strip()
def key(v):
    v=nv(v)
    if v.startswith('-') or v in('?','<nul>',''): return None
    w=re.sub(r"^(l|d|qu|n|s|c|j)'",'',v); w=re.sub(r'[^a-z]','',w)
    if not w or nv(v).rstrip("'-") in STOP or w in STOP: return None
    return w[:3]
def lire(p):
    G=[];V=[]
    for l in open(p,encoding='utf-8'):
        q=l.rstrip('\n').split('\t')
        if q[0]=='pos': continue
        G.append(q[3].rstrip('?')); V.append(q[4])
    return G,V
def clair(p):
    t=open(p,encoding='utf-8').read().split('\n#FIN-ENTETE\n')[-1]; t=re.sub(r'=\s*\n','',t); t=re.sub(r'[{}]','',t)
    return re.findall(r"[A-Za-zÀ-ÿ'.]+",t)
def stats(pairs):
    occ=collections.defaultdict(list)
    for c,v in pairs:
        if v and v!='?': occ[c].append(nv(v))
    # cohérence : paires d'occurrences d'un même code avec même valeur
    same=tot=0
    for c,L in occ.items():
        for i in range(len(L)):
            for j in range(i+1,len(L)): tot+=1; same+=L[i]==L[j]
    T={c:collections.Counter(L).most_common(1)[0][0] for c,L in occ.items()}
    by=collections.defaultdict(list)
    for c,v in T.items():
        k=key(v)
        if k: m=re.match(r'(\d+)(.*)',c); by[m.group(2) or '0'].append((int(m.group(1)),k))
    # tau de Kendall moyen par marque (>=8 entrées) + pureté : part des entrées dont l'initiale est dans l'intervalle interquartile de sa marque
    taus=[];pur=n=0
    for mk,L in by.items():
        if len(L)<8: continue
        conc=disc=0
        for i in range(len(L)):
            for j in range(i+1,len(L)):
                a=(L[i][0]-L[j][0])*((L[i][1]>L[j][1])-(L[i][1]<L[j][1]))
                conc+=a>0; disc+=a<0
        taus.append((conc-disc)/max(conc+disc,1))
        ini=sorted(k[0] for _,k in L); lo,hi=ini[len(ini)//4],ini[3*len(ini)//4]
        pur+=sum(lo<=k[0]<=hi for _,k in L); n+=len(L)
    return (same/tot if tot else 0), (sum(taus)/len(taus) if taus else 0), (pur/n if n else 0)
def aleatoire(G,W,rnd):
    # répartit len(W) mots sur len(G) groupes : chaque mot >=1 groupe, coupures au hasard ; 1er groupe = mot, suivants = '-'
    n=len(G); m=min(len(W),n); cuts=sorted(rnd.sample(range(1,n),m-1)); b=[0]+cuts+[n]; out=[]
    for i in range(m):
        for j in range(b[i],b[i+1]): out.append((G[j],W[i] if j==b[i] else '-x'))
    return out
if __name__=='__main__':
    seed,N=int(sys.argv[1]),int(sys.argv[2]); rnd=random.Random(seed)
    L=[('alignements/N05-align.tsv','clairs/N05-clair.txt'),('alignements/N09-align.tsv','clairs/N09-clair.txt')]
    real=[];data=[]
    for a,c in L:
        G,V=lire(a); real+=list(zip(G,V)); data.append((G,clair(c)))
    r=stats(real); print('REEL       coherence=%.3f tau_moyen=%.3f purete=%.3f'%r)
    S=[stats([p for G,W in data for p in aleatoire(G,W,rnd)]) for _ in range(N)]
    for i,nm in enumerate(('coherence','tau_moyen','purete')):
        v=[s[i] for s in S]; print('TEMOINS %-10s max=%.3f moy=%.3f  reel-max=%+.3f  rang=%d/%d'%(nm,max(v),sum(v)/N,r[i]-max(v),sum(x>=r[i] for x in v),N))
