import sys,re,random,os
sys.path.insert(0,os.path.dirname(__file__))
from outil import norm as norm0,groupes,lcs
def norm(w):
    # normalisation v3 (PREREG-L0127) : outil.norm + ch->g, ph->f, dt/th->t, finale -en/-e/-n retirée (flexion)
    w=norm0(w).replace('ch','g').replace('ph','f').replace('dt','t').replace('th','t')
    for suf in ('en','e','n'):
        if len(w)>3 and w.endswith(suf): w=w[:-len(suf)]; break
    return w
# mesure_v3.py TABLE CHIFFRE CLAIR SEED NCTRL  (PREREG-L0127)
# décodage : valeur 'x-' se colle au morceau suivant, '-x' au précédent, '<nul>' supprimé, code inconnu = '#'
# mot décodé = mot assemblé sans '#'; score = LCS(mots décodés, mots du clair)/nb mots décodés ; contrôles = valeurs permutées
def charge(p):
    T={}
    for l in open(p,encoding='utf-8'):
        q=l.rstrip('\n').split('\t')
        if q[0]!='code' and len(q)>1: T[q[0]]=q[1]
    return T
def assemble(T,G):
    P=[]
    for c,_ in G:
        v=T.get(c)
        if v=='<nul>': continue
        if v is None: v='#'
        P.append((v.startswith('-'),v.strip('-'),v.endswith('-')))
    s=''
    for i,(l,core,r) in enumerate(P):
        if i and not (l or P[i-1][2]): s+=' '
        s+=core
    return s
def mots(T,G): return [norm(w) for w in assemble(T,G).split() if '#' not in w and norm(w)]
def clair(p):
    t=open(p,encoding='utf-8').read().split('\n#FIN-ENTETE\n')[-1]
    t=re.sub(r'-\s*\n\s*','',t)
    return [w for w in (norm(x) for x in re.findall(r"[\wÀ-ÿ']+",t)) if w]
def score(T,G,C):
    d=mots(T,G); return (lcs(d,C)/len(d) if d else 0.0),len(d)
if __name__=='__main__':
    T=charge(sys.argv[1]); G=groupes(sys.argv[2])
    if sys.argv[3]=='-':
        print(assemble(T,G)); sys.exit()
    C=clair(sys.argv[3]); s,n=score(T,G,C); rnd=random.Random(int(sys.argv[4])); codes=list(T); vals=list(T.values()); ctrl=[]
    for _ in range(int(sys.argv[5])):
        rnd.shuffle(vals); ctrl.append(score(dict(zip(codes,vals)),G,C)[0])
    print('score=%.4f mots_decodes=%d groupes=%d mots_clair=%d ctrl_max=%.4f ctrl_moy=%.4f ecart=%.4f'%(s,n,len(G),len(C),max(ctrl),sum(ctrl)/len(ctrl),s-max(ctrl)))
