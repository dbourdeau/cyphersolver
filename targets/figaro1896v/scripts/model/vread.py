# rank French words for each V code word. usage: vread.py KNOWNSET(A|AB) LAM
from mlm import *
import re,sys
src=open('../../scripts/read.py',encoding='utf-8').read();src=src[:src.index('cnt=')]
ns={};exec(src,ns);A,B,X,XB,FIX,Dd,C=[ns[k] for k in('A','B','X','XB','FIX','D','C')]
KN=sys.argv[1];LAM=float(sys.argv[2])
EXP=dict(ad='adore',étern='éternellement',supp='supplie',suppl='supplie',jam='jamais',sep='séparation',cruel='cruelle',att='attends',enc='encore',touj='toujours',pens='pense',maint='maintenant',suivr='suivre',cons='conseil',proch='prochain',heur='heureux',nouv='nouvelles',pr='pour',aff='affaires',absol='absolument',av='avec',cour='courage',conf='confiance',exist='existe',tt='tout',ret='retour',pend='pendant',env='envoie',abs='absence',compri='compris',gonflan='gonflé',etre='être',reve='rêve',verite='vérité',plutot='plutôt',lis='lis',insals='insultes',sec='seconde',meche='mèche',v=None)
EXP.pop('v')
def norm(w):
    w=w.lower().strip('.,');w=FIX.get(w,w);return 'ezi' if w=='ézi' else w
code=re.compile(r'(lar|dri|gal|fra|fle|mi|er|ca|nu|a|des|es|ru|du|ce|co|mu|ga|ta|are|al|hra)([bcdfghjklmnprstvxz]|nt)[a-z]?[aou]s?$')
def known(w):
    m=re.fullmatch('a([bcdfgj])o',w)
    if m:return Dd[m[1]]
    if re.fullmatch('ba(.)o|be(.)a|bi(.)u|bo(.)i',w):return 'reçu lettre'
    if w in X:return X[w].replace('-',' ')
    if w in XB:return XB[w]
    if w in A:return A[w]
    if 'B' in KN and w in B:return B[w].replace('-',' ')
    if w in EXP:return EXP[w]
    if code.fullmatch(w) or w in('kleur','rhhm','myvyl','zuvly','licm','joc','nbyke','nyvro','nlea','mir','dibro','dazo','alepo','ergoe','ador','anodrilo','erto','galkio'):return None
    return w
ads=[[norm(w) for w in l.split()[1:]] for l in open('../../transcription.txt',encoding='utf-8')]
occ=collections.defaultdict(list)
for x in ads:
    k=[known(w) for w in x]
    for i,w in enumerate(x):
        if code.fullmatch(w) and not re.fullmatch('a([bcdfgj])o|ba.o|be.a|bi.u|bo.i',w):
            h=[None if y==w else z for y,z in zip(x,k)];occ[w].append(enc(h+['.'],i))
P0=torch.load('P0.pt');clear={w for x in ads for w in x if known(w)==w}|set(EXP.values())
ws=[w for w,q in sorted(occ.items(),key=lambda t:-len(t[1])) if len(q)>=int(sys.argv[3])]
for w in ws:
    L=slots(occ[w]);s=combine(L,P0,LAM);o=s.argsort(descending=True)[:9]
    kn=A.get(w) or B.get(w) or ''
    print('%-6s %2d %-14s'%(w,len(occ[w]),('['+kn+']') if kn else ''),' '.join('%s%s:%.1f'%(CAND[i],'*' if CAND[i] in clear else '',s[i]-s[o[0]]) for i in o))
