import sys,re,random,unicodedata
# mesure_berlin.py TABLE CHIFFRE CLAIR SEED NCTRL   (PREREG-BERLIN ; copie à l identique de inv255/scripts/mesure_l255.py, en-tête seul changé)
# Autonome ; reprend la normalisation néerlandaise de mesure_v3.py / outil.py (inv. 363, PREREG-L0127/R4).
# TABLE : TSV, en-tête 'code', colonnes code, valeur[, classe] ; tous les codes du fichier sont utilisés.
# Groupes : 1-3 chiffres + marque éventuelle parmi = - ~ v : + . ^ " ; '?' final ignoré pour le code ; '[n]' (correction
#  suscrite) ignoré ; '--', '(', ')', '"' isolé ignorés ; lignes '#', '==', 'CLAIR:' et vides ignorées ; préfixes '<page>' et 'Lnn' ignorés.
# Décodage : '<nul>' supprimé ; code inconnu = '#' ; 'x-' collé au suivant, '-x' au précédent. Mot décodé = mot assemblé sans '#'.
# Normalisation (les deux côtés) : NFKD sans accents, minuscules, ij->y, ck->k, z->s, ae/aa->a, ee->e, oo->o, lettres/chiffres
#  seuls ; puis ch->g, ph->f, dt->t, th->t ; finale -en, sinon -e, sinon -n retirée si longueur > 3.
# Score = LCS(mots décodés, mots du clair) / nb de mots décodés ; contrôles = valeurs permutées entre codes (graine, NCTRL).
GR=re.compile(r'^(\d{1,3})([=\-~v:+.^"]?)\??(\[\d+\])?\??$')
def norm(w):
    w=unicodedata.normalize('NFKD',w).encode('ascii','ignore').decode().lower()
    w=w.replace('ij','y').replace('ck','k').replace('z','s').replace('ae','a').replace('aa','a').replace('ee','e').replace('oo','o')
    w=re.sub(r'[^a-z0-9]','',w)
    w=w.replace('ch','g').replace('ph','f').replace('dt','t').replace('th','t')
    for suf in ('en','e','n'):
        if len(w)>3 and w.endswith(suf): w=w[:-len(suf)]; break
    return w
def groupes(p):
    G=[]
    for l in open(p,encoding='utf-8'):
        if l.startswith('#') or l.startswith('CLAIR:') or l.startswith('==') or not l.strip(): continue
        for t in l.split('#')[0].split():
            m=GR.match(t)
            if m: G.append(m.group(1)+m.group(2))
    return G
def charge(p):
    T={}
    for l in open(p,encoding='utf-8'):
        q=l.rstrip('\n').split('\t')
        if q[0]!='code' and not q[0].startswith('#') and len(q)>1 and q[1]: T[q[0]]=q[1]
    return T
def assemble(T,G):
    P=[]
    for c in G:
        v=T.get(c)
        if v=='<nul>': continue
        if v is None: v='#'
        P.append((v.startswith('-'),v.strip('-'),v.endswith('-')))
    s=''
    for i,(l,core,r) in enumerate(P):
        if i and not (l or P[i-1][2]): s+=' '
        s+=core
    return s
def mots(T,G): return [x for x in (norm(w) for w in assemble(T,G).split() if '#' not in w) if x]
def clair(p):
    t=open(p,encoding='utf-8').read().split('\n#FIN-ENTETE\n')[-1]
    t=re.sub(r'[=\-]\s*\n\s*','',t); t=re.sub(r'\[barré:[^\]]*\]','',t); t=re.sub(r'[{}]','',t)
    return [w for w in (norm(x) for x in re.findall(r"[\wÀ-ÿ]+",t)) if w]
def lcs(a,b):
    prev=[0]*(len(b)+1)
    for x in a:
        cur=[0]
        for j,y in enumerate(b): cur.append(prev[j]+1 if x==y else max(prev[j+1],cur[j]))
        prev=cur
    return prev[-1]
def score(T,G,C):
    d=mots(T,G); return (lcs(d,C)/len(d) if d else 0.0),len(d)
if __name__=='__main__':
    T=charge(sys.argv[1]); G=groupes(sys.argv[2])
    if sys.argv[3]=='-': print(assemble(T,G)); sys.exit()
    C=clair(sys.argv[3]); s,n=score(T,G,C); rnd=random.Random(int(sys.argv[4])); codes=list(T); vals=list(T.values()); ctrl=[]
    for _ in range(int(sys.argv[5])):
        rnd.shuffle(vals); ctrl.append(score(dict(zip(codes,vals)),G,C)[0])
    print('score=%.4f mots_decodes=%d groupes=%d mots_clair=%d ctrl_max=%.4f ctrl_moy=%.4f ecart=%.4f'%(s,n,len(G),len(C),max(ctrl),sum(ctrl)/len(ctrl),s-max(ctrl)))
