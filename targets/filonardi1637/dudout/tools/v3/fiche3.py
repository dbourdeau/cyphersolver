# Fiche de lecture NON VALIDÉE v3 (03/12/2026) — système A, clé v3 (v2 + propositions Fable), décodeur m4 (v3).
# Différence avec fiche.py v2 : une lettre exacte donnée par une valeur Fable seule est {probable} (classe P, marquée 'F').
# Classe chaque lettre des portions CHIFFRÉES du déchiffrement d'époque :
#   sûr       = donnée telle quelle par le décodage clé v2 (bloc identique de l'alignement) ;
#   probable  = un jeton est présent à cette place mais la clé v2 donne une autre valeur (bloc ≤ 2 lettres) ;
#   restitué  = la clé v2 ne donne rien d'utilisable (trou ou écart de 3 à 5 lettres) : lettre prise au déchiffrement d'époque ;
#   irrésolu  = écart de ≥ 6 lettres : le chiffre n'est pas lisible avec la clé v2 (texte connu seulement par le déchiffrement d'époque).
# Lettre doublée absente du décodage (le chiffre n'écrit pas les doubles) : même classe que sa jumelle.
# Usage : python3 -I fiche.py <dossier ms437> <sortie.md> <sortie.json>
import sys,os,re,json,difflib,unicodedata
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','v2'))
from data import cipher_segments,norm
from m4 import decode4,construction_lm
B=sys.argv[1]
KEY=json.load(open(os.path.join(B,'cle','KEY-SYSA-v3.json'))); LMOD=construction_lm(B)
def clean(x):
    x=re.sub(r'\{barré ?:[^}]*\}','',x); x=re.sub(r'\{interligne ?:[^}]*\}','',x)
    return x.replace('(?)','').replace('[','').replace(']','').replace('…','')
def nc(c):
    c=''.join(k for k in unicodedata.normalize('NFD',c.lower()) if not unicodedata.combining(k))
    c=c.replace('j','i').replace('v','u'); return c if re.fullmatch(r'[a-z]',c) else ''
def nmap(O):
    s=[];m=[]
    for i,c in enumerate(O):
        k=nc(c)
        if k: s.append(k); m.append(i)
    return ''.join(s),m
def reftext(path,prefix):
    return clean(' '.join(l.rstrip('\n').split('\t',1)[1] for l in open(path,encoding='utf-8') if re.match(r'^'+prefix+r'\.\d\d\t',l)))
def find_anchor(P,a,pos):
    a=norm(a); i=P.find(a,pos); L=len(a)
    if i<0:
        i=P.find(a[2:14],pos)
        if i>=0: i-=2
    if i<0: raise ValueError(a)
    return i,i+L
def classify(dec,ref,src):
    cls=['?']*len(ref); fab=[False]*len(ref)
    sm=difflib.SequenceMatcher(None,dec,ref,autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        n=j2-j1
        for j in range(j1,j2):
            if op=='equal':
                if src[i1+(j-j1)]=='F': cls[j]='P'; fab[j]=True
                else: cls[j]='S'
            elif n>=6: cls[j]='I'
            elif op=='replace' and n<=2: cls[j]='P'
            else: cls[j]='R'
    # lettres doublées
    for j in range(len(ref)):
        if cls[j] in 'RI' and j>0 and ref[j]==ref[j-1] and cls[j-1] in 'SP': cls[j]=cls[j-1]
        elif cls[j] in 'RI' and j+1<len(ref) and ref[j]==ref[j+1] and cls[j+1] in 'SP': cls[j]=cls[j+1]
    return cls,fab
def page(name,O,parts):
    """O = texte d'époque nettoyé ; parts = [(kind,(n0,n1),digits)] en coordonnées normalisées"""
    P,M=nmap(O); assert P
    C=['C']*len(P); FAB=[False]*len(P); dig=0; dig6=0; decs=[]
    for kind,(a,b),d in parts:
        if kind!='N': continue
        r,_=decode4(d,KEY,LMOD); dec=''.join(c for c,_ in r); src=[p for _,p in r]
        decs.append(dec); dig+=len(d); dig6+=len(d.replace('6',''))
        cl,fb=classify(dec,P[a:b],src)
        for k,c in enumerate(cl): C[a+k]=c; FAB[a+k]=fb[k]
    # rendu
    oc=[None]*len(O)
    for k,i in enumerate(M): oc[i]=C[k]
    for i in range(len(O)):
        if oc[i] is None:
            l=next((oc[j] for j in range(i-1,-1,-1) if oc[j] is not None and nc(O[j])),None)
            r=next((oc[j] for j in range(i+1,len(O)) if oc[j] is not None and nc(O[j])),None)
            oc[i]=l if l==r else '-'
    OPEN={'S':'','P':'{','R':'[','I':'‹','C':'«','-':'','?':'⁇'}; CLOSE={'S':'','P':'}','R':']','I':'›','C':'»','-':'','?':'⁇'}
    out=[];cur=None
    for i,c in enumerate(O):
        k=oc[i]
        if k!=cur:
            if cur: out.append(CLOSE[cur])
            if k: out.append(OPEN[k])
            cur=k
        out.append(c)
    if cur: out.append(CLOSE[cur])
    txt=re.sub(r'\s+',' ',''.join(out)).strip()
    assert '?' not in C
    cnt={k:sum(1 for c in C if c==k) for k in 'SPRI'}
    tot=sum(cnt.values())
    # mots (portions chiffrées seulement)
    words=[];cw=[]
    for k,i in enumerate(M):
        if cw and i!=M[k-1]+1 and not O[M[k-1]+1:i].strip()=='' : words.append(cw); cw=[]
        elif cw and i!=M[k-1]+1: words.append(cw); cw=[]
        cw.append(C[k])
    if cw: words.append(cw)
    words=[w for w in words if 'C' not in w]
    wr=sum(1 for w in words if all(c in 'SP' for c in w))
    return {'page':name,'letters':tot,'counts':cnt,'probable_fable':sum(FAB),'read':cnt['S']+cnt['P'],'pct':round(100*(cnt['S']+cnt['P'])/tot,1),
            'words':len(words),'words_read':wr,'digits':dig,'digits_no6':dig6,'text':txt,'decoded':decs}
R=[]
# f.92r-92v -> 93r
O=reftext(os.path.join(B,'transcription','CLAIR-f93r-v1.txt'),'93r')
s=open(os.path.join(B,'fiche','stream-f92-v1.txt')).read().split('|')
P,M=nmap(O)
def nidx(oi):  # premier index normalisé >= position originale
    return next(k for k,i in enumerate(M) if i>=oi)
a=O.index('del 1592'); b=O.index('come avvisai'); cc=O.index('con la recusatione'); d=O.index('del 1572')
cut=[(0,a),(a+8,b),(cc+6,d),(d+8,len(O))]
parts=[('N',(nidx(x) if x<len(O) else len(P), nidx(y) if y<len(O) else len(P)),s[k]) for k,(x,y) in enumerate(cut)]
R.append(page('f. 92r-92v → 93r (16 mai 1637)',O,parts))
# f.87r-87v -> 88r (référence abrégée)
sg=cipher_segments([(os.path.join(B,'test-f87','C_f87r.txt'),'87r'),(os.path.join(B,'test-f87','D_f87v.txt'),'87v')])
N=[x for k,x in sg if k=='N']
O=reftext(os.path.join(B,'test-f87','CLAIR-f88r-v1.txt'),'88r'); P,M=nmap(O)
R.append(page('f. 87r-87v → 88r (12 mai 1637, référence abrégée)',O,[('N',(0,len(P)),N[0])]))
# f.174r -> 174v ; f.188r -> 188v
for nm,fold,cf,cp,rf,rp in [('f. 174r → 174v (10 oct. 1637)','construction-f174','T_f174r.txt','174r','CLAIR-f174v-v1.txt','174v'),
                             ('f. 188r → 188v (7 nov. 1637, HOLDOUT, lu après la mesure)','holdout-f188','E_f188r.txt','188r','CLAIR-f188v-v1.txt','188v')]:
    sg=cipher_segments([(os.path.join(B,fold,cf),cp)])
    O=reftext(os.path.join(B,fold,rf),rp); P,M=nmap(O)
    parts=[];pos=0
    for k,x in sg:
        if k=='C':
            i,j=find_anchor(P,x,pos); parts[-1]=('N',(parts[-1][1][0],i),parts[-1][2]); parts.append(('C',(i,j),x)); pos=j
        else: parts.append(('N',(pos,len(P)),x))
    R.append(page(nm,O,parts))
md=[]
for r in R:
    c=r['counts']
    md.append('### %s\n- chiffres (hors clair intercalé) : %d (%d sans les 6 nuls)\n- lettres des portions chiffrées : %d — sûres %d, {probables} %d (dont %d par une valeur Fable seule), [restituées] %d, ‹irrésolues› %d\n- **lu par le sens (sûr + probable) : %d/%d = %s %%** ; mots entièrement lus : %d/%d = %s %%\n\n%s\n'%(
        r['page'],r['digits'],r['digits_no6'],r['letters'],c['S'],c['P'],r['probable_fable'],c['R'],c['I'],r['read'],r['letters'],str(r['pct']).replace('.',','),r['words_read'],r['words'],str(round(100*r['words_read']/r['words'],1)).replace('.',','),r['text']))
open(sys.argv[2],'w').write('\n'.join(md))
json.dump(R,open(sys.argv[3],'w'),ensure_ascii=False,indent=1)
for r in R: print(r['page'],r['letters'],r['counts'],r['probable_fable'],r['pct'],r['words_read'],r['words'],r['digits'],r['digits_no6'])
