# version 5, 29 December 2026 (after Daniel Navarro Leiva's notes and the two clear ads he found). applies the dictionary to every ad. A = supported by an independent check, or read by hand first and then found again by the language model and by blind readers; B = likely (marked ?); G = guess only (marked ??), not counted as read
import re,datetime,collections,sys
A=dict(ako='lundi',ezi='pas',driko='suis',drilo='es',larco='jour',flero='lettre',fleros='lettres',drivo='veux',larso='bon',frapa='amour',miro='mon',frada='temps',larto='froid',driso='espère',miso='ton',larpo='merci',galko='souvenir',mijo='avec-toi',milo='à-toi')
B=dict(erdo="t'aime/t'adore",erco="t'adore/t'aime",erbo='envoie',erxo='dis',erso='lu',drimo='est',drijo='reste',drixo='être',drito='fais/souhaite',drido='venir/voir',frata='baisers',fraxa='lèvres',galbo='sexe-féminin',
 lardo='triste/mauvais',larvo='exquis',erzo='reçu',flebo='voyage/retour',drizo='être',larko='content',mito='tes/mes',mico='à-toi/tien',mizo='près-de-toi',migo='avec-toi',mivo='de-toi',mifo='en-toi/pour-toi',esbo='sans')
G=dict(galda='sexe-masculin/coeur',larmo='triste/heureux',larzo='fou/entier',fraza='photo/cheveux',frasa='caresses/baisers',frava='corps/coeur',nufa='lettre/photo',nuba='nuit/santé',nula='longue',nuda='femme/mari',nuka='mari',frama='pourquoi',larjo='long/triste',mixo='encore/toute',
 flego='revoir/nouvelles',flegos='nouvelles',dribo='pars',drico='attends/arrive',dripo='rêve',capro='demain/chérie',cagro='chérie/car',cabro='chérie/car',cacro='chérie/comme',desvo='que/toujours',larxo='longue/bonne',fleco='mettre',flezo='recevoir/écrire',fleso='écrire',erto='affreux')
X=dict(yhliony='en-route',zyl='fer',zlcmyol='friseur',wbuox='chaud',xicanm='doigts',hycay='neige',muay='sage',lyjim='repos')
XB=dict(mudy='sage',utay='ange',lhoay='rouge',pcyh='viens',vihbyom='bonheur',nloyf='cruel',zionaly='foutre',zuvly='fabre')
FIX=dict(tjo='ajo',aio='ado',afa='afo',mijs='mijo',mjpo='mijo',lafcc='larco',galbe='galbo',diriko='driko',hrada='frada',larja='larjo',drija='drijo',fraxas='fraxa',orco='erco',gala='galda',galkio='galko',drila='dribo',erdc='erdo',toni='touj',tonj='touj',bign='bigu',bijo='biju',meche='mèche')
D=dict(zip('bcdfgj',['mardi','mercredi','jeudi','vendredi','samedi','dimanche']));C='bcdfgjklmnprstvxz'
code=re.compile(r'(lar|dri|dir|gal|fra|fle|mi|er|ca|nu|a|des|es|ru|du|ce|co|mu|ga|ta|are|al|hra)([bcdfghjklmnprstvxz]|nt)[a-z]?[aou]s?$')
cnt=collections.Counter();un=collections.Counter()
def one(w):
    w=w.lower().strip('.,');w=FIX.get(w,w)
    if w=='ézi':w='ezi'
    if w=='flézo':w='flezo'
    m=re.fullmatch('a([bcdfgj])o',w)
    if m:cnt['A']+=1;return D[m[1]]
    m=re.fullmatch('a([lmnprstvxz])o',w)
    if m:cnt['B']+=1;return '%d(h)?'%(C.index(m[1])+1)
    if w=='anodrilo':cnt['B']+=1;return '10(h)? es'
    m=re.fullmatch('ba(.)o|be(.)a|bi(.)u|bo(.)i',w)
    if m:
        i=[k for k in range(4) if m[k+1]][0];cnt['A']+=1;k=i*17+C.index(m[i+1])+1;t=datetime.date(1896,8,4)+datetime.timedelta(k);return '{%d=%d/%d}'%(k,t.day,t.month)
    if w in X:cnt['A']+=1;return X[w].upper()
    if w in XB:cnt['B']+=1;return XB[w].upper()+'?'
    if w in A:cnt['A']+=1;return A[w]
    if w in B:cnt['B']+=1;return B[w]+'?'
    if w in G:cnt['guess']+=1;return '['+w+'='+G[w]+'??]'
    if code.fullmatch(w) or w in('kleur','rhhm','myvyl','licm','joc','nbyke','nyvro','nlea','mir','dibro','dazo','alepo','ergoe','ador','anodrilo','erto','galkio'):
        cnt['-']+=1;un[w]+=1;return '['+w+']'
    cnt['clear']+=1;return w
for l in open('transcription.txt',encoding='utf-8'):
    d,*w=l.split();x=' '.join(map(one,w));print(d,x)
n=sum(v for k,v in cnt.items() if k!='clear');print(cnt,'coded',n,'unread %.0f%%, of these with a guess %.0f%%'%(100*(cnt['-']+cnt['guess'])/n,100*cnt['guess']/n),'firm %.0f%% likely %.0f%%'%(100*cnt['A']/n,100*cnt['B']/n));print(un.most_common(45))
