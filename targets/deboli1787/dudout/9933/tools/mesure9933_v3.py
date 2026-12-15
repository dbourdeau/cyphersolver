#!/usr/bin/env python3
"""mesure9933_v3.py — mesure d'une clé 9933 FIGÉE sur une pièce (chiffré + clair), avec recollage des mots coupés entre groupes.
Usage : mesure9933_v3.py KEY.tsv chiffre.txt clair.txt [ntem] [--piece Z3-43] [--keep-struck] [--no-rule5] [--seed N]
  (chiffre.txt / clair.txt : format du dossier ; --piece choisit une pièce dans un fichier multi-pièces « ######## PIÈCE X »)
Différences avec v2 (déclarées) :
 1. PAS de bande : DP exacte sur toute la matrice groupes × caractères (numpy) -> plus de déraillement vers le mot 300-400.
 2. Dénominateur = TOUS les mots / caractères du clair (v2 ne comptait que les mots « couverts » : fin libre côté clair = biais
    favorable). Seule liberté : la queue du chiffré peut rester sans clair (clair tronqué) ; elle est comptée et affichée.
 3. Recollage : un mot du clair est LU si chacun de ses caractères tombe dans la portion d'un groupe dont la valeur de clé est
    IDENTIQUE à cette portion du clair (les frontières de groupes sont libres : un groupe peut finir un mot et commencer le
    suivant, « dela », « quil », fragments de syllabe). Aucune tolérance : une lettre fausse = mot non lu.
 4. Caractères justes = caractères du clair couverts par une valeur identique / tous les caractères du clair (strict) ;
    lecture « large » (indicative, donnée à part, avec ses propres témoins) : ajoute les valeurs à une lettre près en début/fin
    (ment/ement) et les valeurs de même radical (≥ 3 lettres communes en tête) à désinence différente (chose/choses,
    demand/demander) : la table est un répertoire à radicaux, le déchiffreur d'époque choisissait la désinence par le sens.
 4bis. Un groupe peut rester SANS correspondant dans le clair (clair abrégé, lacunaire ou réécrit) au coût fixe SAUT=2,5 ;
    cela ne peut pas fabriquer de mot lu (le dénominateur reste tous les mots du clair) ; le nombre de sauts est affiché.
 5. Groupes barrés (~g) retirés (v2 les décodait) ; nuls : ligne « # nuls: » de la clé + 9933, 14, 1-9 ; règle optionnelle
    « tout groupe contenant le chiffre 5 est nul/erreur » (hypothèse du rapport ; --no-rule5 pour la couper).
 Normalisation R2 inchangée (minuscules, accents ôtés, y→i, v→u, w→u, doubles réduites, ponctuation ôtée).
 Témoins : ntem clés mélangées (permutation des valeurs entre groupes de la clé), graine 20261106 par défaut."""
import sys,re,unicodedata,random,collections
import numpy as np
def nrm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('y','i').replace('v','u').replace('w','u'); s=re.sub('[^a-z]','',s)
    return re.sub(r'(.)\1+',r'\1',s)
def read_piece(fn,piece=None):
    out=[];cur=None;multi=False
    for l in open(fn,encoding='utf-8'):
        m=re.match(r'#+ PIÈCE (\S+)',l)
        if m: cur=m.group(1); multi=True; continue
        if l.startswith('#') or not l.strip(): continue
        if multi and piece and cur!=piece: continue
        out.append(l.rstrip('\n'))
    return out
def groups(fn,piece=None,keep_struck=False):
    out=[]
    for l in read_piece(fn,piece):
        for t in l.split()[1:]:
            if t.startswith('~') and not keep_struck: continue
            t=t.replace('~','').rstrip('?')
            if t: out.append(t)
    return out
def clair_words(fn,piece=None):
    txt=' '.join(read_piece(fn,piece)).replace("'",' ').replace('’',' ')
    return [w for w in (nrm(x) for x in txt.split()) if w]
def load_key(fn):
    key={};nulls=set()
    for l in open(fn,encoding='utf-8'):
        if l.startswith('# nuls:'): nulls|=set(l.split(':',1)[1].split()); continue
        if l.startswith('#') or not l.strip() or l.startswith('groupe\t'): continue
        p=l.rstrip('\n').split('\t')
        if len(p)>1 and nrm(p[1]): key[p[0]]=nrm(p[1])
    return key,nulls
def isnull(g,nulls,rule5=True):
    b=re.sub('[a-z]$','',g)
    return g in nulls or b in('9933','14') or (b.isdigit() and int(b)<10) or (rule5 and '5' in b)
SAUT=2.5   # coût d'un groupe laissé sans correspondant (> groupe inconnu 1,5 ; < valeur fausse) ; ne peut pas créer de mot lu
class Text:
    def __init__(s,W):
        s.W=W; s.C=''.join(W); s.m=len(s.C); s.pos={}
        for l in range(1,20):
            d=collections.defaultdict(list)
            for j in range(s.m-l+1): d[s.C[j:j+l]].append(j)
            s.pos[l]={k:np.array(v) for k,v in d.items()}
    def where(s,v): return s.pos.get(len(v),{}).get(v)
def align(vals,T):
    n=len(vals); m=T.m; INF=np.float32(1e9)
    prev=np.full(m+1,INF,dtype=np.float32); prev[0]=0
    BP=np.zeros((n,m+1),dtype=np.int8); ST=np.zeros((n,m+1),dtype=np.int8); endcol=np.full(n+1,INF,dtype=np.float32)
    for i,v in enumerate(vals):
        cur=prev+np.float32(SAUT); BP[i,:]=-1; ST[i,:]=-1      # groupe sans correspondant dans le clair (lacune / réécriture)
        def relax(l,cost,st,idx=None):
            if l<0 or l>m: return
            if idx is None:
                cand=prev[:m+1-l]+np.float32(cost); b=cand<cur[l:]
                cur[l:][b]=cand[b]; BP[i,l:][b]=l; ST[i,l:][b]=st
            else:
                idx=idx[idx+l<=m]
                if len(idx)==0: return
                cand=prev[idx]+np.float32(cost); tgt=idx+l; b=cand<cur[tgt]
                cur[tgt[b]]=cand[b]; BP[i,tgt[b]]=l; ST[i,tgt[b]]=st
        if v is None:
            for l in range(0,13): relax(l,1.5+0.05*l,0)
        else:
            L=len(v)
            for l in range(max(0,L-2),L+5): relax(l,0.6+0.8*max(L,l),1)       # valeur fausse
            p=T.where(v)
            if p is not None:
                relax(L,0.0,3,p)                                              # identique
                relax(L+1,1.0,2,p); relax(L+1,1.0,2,p[p>0]-1)                 # une lettre de plus dans le clair (fin / début)
            if L>=4:                                                          # même radical, désinence différente (≤ 3 lettres)
                q=max(3,L-3); pq=T.where(v[:q])
                if pq is not None:
                    for l in range(q,L+4):
                        if l!=L: relax(l,1.2,4,pq)
            if L>=3:
                for u in (v[:-1],v[1:]):
                    q=T.where(u)
                    if q is not None: relax(L-1,1.0,2,q)
        prev=cur; endcol[i+1]=cur[m]
    iend=int(np.argmin(endcol[1:]))+1 if n else 0
    j=m; spans=[None]*n
    for i in range(iend-1,-1,-1):
        l=int(BP[i,j])
        if l<0: spans[i]=(j,j,-1)
        else: spans[i]=(j-l,j,int(ST[i,j])); j-=l
    return spans,n-iend
def measure(gs,key,nulls,W,T=None,rule5=True):
    T=T or Text(W)
    kept=[g for g in gs if not isnull(g,nulls,rule5)]
    vals=[key.get(g) for g in kept]
    spans,tail=align(vals,T)
    ok=np.zeros(T.m,dtype=bool); near=np.zeros(T.m,dtype=bool)
    for sp,v in zip(spans,vals):
        if sp is None: continue
        a,b,st=sp
        if st==3: ok[a:b]=True
        elif st in (2,4): near[a:b]=True
    read=0;p=0;bad=[];readL=0;okn=ok|near
    for w in W:
        if ok[p:p+len(w)].all(): read+=1
        else: bad.append(w)
        if okn[p:p+len(w)].all(): readL+=1
        p+=len(w)
    cov=sum(1 for v in vals if v)/max(1,len(vals))
    return dict(S_large=readL/max(1,len(W)),S=read/max(1,len(W)),lus=read,mots=len(W),chars=float(ok.mean()) if T.m else 0.0,
                chars_large=float((ok|near).sum()-0.0)/max(1,T.m),couv=cov,nonnuls=len(vals),queue=tail,sautes=sum(1 for x in spans if x is not None and x[2]==-1),bad=bad,spans=spans,kept=kept,vals=vals)
def temoins(gs,key,nulls,W,nt,seed=20261106,rule5=True):
    T=Text(W); rng=random.Random(seed); ks=sorted(key); out=[]
    for t in range(nt):
        vs=[key[k] for k in ks]; rng.shuffle(vs); r=measure(gs,dict(zip(ks,vs)),nulls,W,T,rule5); out.append((r['S'],r['chars'],r['S_large'],r['chars_large']))
    return out
if __name__=='__main__':
    a=sys.argv[1:]; opt={}
    for o in ('--piece','--seed'):
        if o in a: i=a.index(o); opt[o]=a[i+1]; del a[i:i+2]
    ks='--keep-struck' in a; r5='--no-rule5' not in a; a=[x for x in a if not x.startswith('--')]
    key,nulls=load_key(a[0]); gs=groups(a[1],opt.get('--piece'),ks); W=clair_words(a[2],opt.get('--piece')); nt=int(a[3]) if len(a)>3 else 0
    r=measure(gs,key,nulls,W,rule5=r5)
    print(f"# {a[1]} ↔ {a[2]} ; clé {a[0]} ({len(key)} valeurs) ; pièce {opt.get('--piece','(fichier entier)')}")
    print(f"groupes {len(gs)} (non nuls {r['nonnuls']}) ; COUVERTURE {r['couv']:.3f} ; groupes en queue sans clair : {r['queue']} ; groupes sautés (sans correspondant dans le clair) : {r['sautes']}")
    print(f"MOTS LUS {r['lus']}/{r['mots']} : S = {r['S']:.4f} ; CARACTÈRES JUSTES (strict) = {r['chars']:.4f} ; (large : {r['chars_large']:.4f})")
    print(f"LECTURE LARGE (indicative : valeur à une lettre près en début/fin, ou même radical ≥ 3 lettres avec désinence différente ≤ 3 lettres) : mots {r['S_large']:.4f}, caractères {r['chars_large']:.4f}")
    print('non lus (40 premiers) : '+' '.join(r['bad'][:40]))
    if nt:
        Tm=temoins(gs,key,nulls,W,nt,int(opt.get('--seed',20261106)),r5)
        mS=max(x[0] for x in Tm); mC=max(x[1] for x in Tm)
        print(f"témoins lecture large : mots max {max(x[2] for x in Tm):.4f}, caractères max {max(x[3] for x in Tm):.4f}")
        print(f"témoins ({nt}) : S max {mS:.4f}, médiane {sorted(x[0] for x in Tm)[nt//2]:.4f} ; caractères max {mC:.4f} ; marges : S {r['S']-mS:+.4f}, caractères {r['chars']-mC:+.4f}")
