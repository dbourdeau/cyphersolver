import sys,re,random,unicodedata
# mesure_fr.py TABLE CHIFFRE CLAIR SEED NCTRL   (PREREG-L319-0557, répertoire français 1808)
# TABLE : TSV avec en-tête, colonnes code, valeur[, confiance...] ; tous les codes de la table gelée sont utilisés.
# Groupes : nombre + marque (~ v ' " : = - + . ^ ou rien) ; '?' final ignoré pour le code ; '--', '(', ')', '[n]' ignorés ;
#  lignes '#', 'CLAIR:' ignorées ; préfixe '<page> Lnn' ignoré.
# Décodage : '<nul>' supprimé ; code inconnu = '#' ; 'x-' se colle au morceau suivant, '-x' au précédent.
# Mot décodé = mot assemblé sans '#'. Normalisation (des deux côtés) : NFKD sans accents, minuscules, apostrophes -> espace,
#  ÿ->y, z->s final, lettres seules gardées ; 's'/'x' final retiré si longueur > 3 (pluriels).
# Score = LCS(mots décodés, mots du clair) / nb de mots décodés ; contrôles = valeurs permutées entre codes (graine, NCTRL).
GR=re.compile(r"^(\d{1,3})([~v'\":=\-+.^]?)\??(\[\d+\])?$")
def groupes(p):
    G=[]
    for l in open(p,encoding='utf-8'):
        if l.startswith('#') or l.startswith('CLAIR:') or not l.strip(): continue
        for t in l.split('#')[0].split():
            m=GR.match(t)
            if m: G.append(m.group(1)+m.group(2))
    return G
def charge(p):
    T={}
    for l in open(p,encoding='utf-8'):
        q=l.rstrip('\n').split('\t')
        if q[0]!='code' and len(q)>1 and q[1]: T[q[0]]=q[1]
    return T
def norm(w):
    w=unicodedata.normalize('NFKD',w.replace('ÿ','y')).encode('ascii','ignore').decode().lower()
    w=re.sub(r'[^a-z]','',w)
    if len(w)>3 and w[-1] in 'sx': w=w[:-1]
    return w
def assemble(T,G):
    P=[]
    for c in G:
        v=T.get(c)
        if v=='<nul>': continue
        if v is None or v=='?': v='#'
        P.append((v.startswith('-'),v.strip('-'),v.endswith('-')))
    s=''
    for i,(l,core,r) in enumerate(P):
        if i and not (l or P[i-1][2]): s+=' '
        s+=core
    return s
def mots(T,G):
    out=[]
    for w in assemble(T,G).split():
        if '#' in w: continue
        for x in re.split(r"['’]",w):
            x=norm(x)
            if x: out.append(x)
    return out
def clair(p):
    t=open(p,encoding='utf-8').read().split('\n#FIN-ENTETE\n')[-1]
    t=re.sub(r'[=\-]\s*\n\s*','',t); t=re.sub(r'[{}]','',t); t=re.sub(r'\[barré:[^\]]*\]','',t)
    return [x for x in (norm(w) for w in re.split(r"[\s'’]+",t)) if x]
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
