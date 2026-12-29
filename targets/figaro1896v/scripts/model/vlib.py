from gpu import *
import re,sys
src=open('../../scripts/read.py',encoding='utf-8').read();src=src[:src.index('cnt=')]
ns={};exec(src,ns);A,B,X,XB,FIX,Dd,C=[ns[k] for k in('A','B','X','XB','FIX','D','C')]
FIX.update(diriko='driko',hrada='frada',larja='larjo',drila='dribo',flézo='flezo',fraxas='fraxa',drija='drijo',gala='galda',orco='erco',lafcc='larco')
v=open('vread.py',encoding='utf-8').read();exec(v[v.index('EXP='):v.index('def norm')]);EXP.update(flézo='flezo')
def norm(w):
    w=w.lower().strip('.,');w=FIX.get(w,w);return 'ezi' if w=='ézi' else w
code=re.compile(r'(lar|dri|gal|fra|fle|mi|er|ca|nu|a|des|es|ru|du|ce|co|mu|ga|ta|are|al|hra)([bcdfghjklmnprstvxz]|nt)[a-z]?[aou]s?$')
ODD='kleur rhhm myvyl zuvly licm joc nbyke nyvro nlea mir dibro dazo alepo ergoe ador anodrilo erto galkio cego ceco'.split()
def isnum(w):return re.fullmatch('ba(.)o|be(.)a|bi(.)u|bo(.)i',w)
def base(w):
    m=re.fullmatch('a([bcdfgj])o',w)
    if m:return Dd[m[1]]
    if isnum(w):return 'reçu lettre'
    if w in X:return X[w].replace('-',' ')
    if w in XB:return XB[w]
    if w=='ako':return 'lundi'
    if w in EXP:return EXP[w]
    if code.fullmatch(w) or w in ODD:return None
    return w
ads=[[norm(w) for w in l.split()[1:]] for l in open('../../transcription.txt',encoding='utf-8')]
UNK=sorted({w for x in ads for w in x if base(w) is None})
# full hand dictionary, 29 Dec 2026, second pass (to be tested)
NEW=dict(erzo='reçu',ezi='pas',driko='suis',drilo='es',drimo='est',drijo='serai',larco='jour',
 drito='fais',larso='bon',flebo='voyage',frada='temps',larto='froid',nuba='nuit',larjo='longue',frama='pourquoi',nuda='amant',nuka='mari',
 frapa='amour',fraza='cheveux',frata='baisers',fraxa='lèvres',erdo='chérie',cabro='car',cagro='car',larzo='fou',larvo='heureux',larmo='triste',larpo='reconnaissant',larko='content',
 dribo='pars',drico='attends',driso='espère',drivo='veux',drixo='être',erxo='dire',erbo='envoie',erso='lu',flero='lettre',fleros='lettres',flego='nouvelles',flegos='nouvelles',
 mico='à toi',mijo='à toi',milo='à toi',mivo='de toi',mifo='pour toi',migo='avec toi',miro='mon',miso='ton',mito='mes',esbo='sans',cacro='comme',apo='demain',azo='soir',nufa='réponse')
def fill(x,DIC,hide=None):return [None if y==hide else (base(y) if base(y) is not None else DIC.get(y)) for y in x]
OCC=collections.defaultdict(list)
for a,x in enumerate(ads):
    for i,w in enumerate(x):
        if base(w) is None:OCC[w].append((a,i))
def score(w,DIC,lam=.7):
    q=[enc(fill(ads[a],DIC,w)+['.'],i) for a,i in OCC[w]];L=scores(q);return L.sum(0)-lam*(len(q)-1)*P0
FUN=set('de et à tu je te ma ton mon par pour que si le la un une des du en ne se ce il elle on nous vous lui y a au aux les mes tes ses son sa ta leur ou où mais avec sans sur dans car ni me toi moi es est ai as suis plus bien tout toujours comme'.split())
CONT=torch.tensor([w not in FUN for w in CAND])
