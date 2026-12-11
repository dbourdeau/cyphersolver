import pickle,collections,re,random,json,csv
from key import *
key=pickle.load(open('key_auto.pkl','rb'))
OC,seed=pickle.load(open('full.pkl','rb'))
def sp(c):
    m=re.match(r'(\d+)(.?)',c); return int(m.group(1)),m.group(2)
MAN={ '5':('-ci-','MED',4,'N10 T0113','RÉVISÉ (manuel) : N10 ge-con-CI-pieert, sol-li-CI-tatien ; T0113 de-CI-sive, prin-CI-pes (segmentation ambiguë d\'un groupe) ; début de la série C de la section sans marque'),
 '648v':('-tro-','MED',5,'N02 N10 T0113 T0122b T0167','RÉVISÉ (manuel) : Zas-TRO-w ×3 (336: 561+ 648v 938v), afge-TRO-kken, ont-TRO-kken ; ordre : 647v treden < tro < 649v troupes'),
 '136:':('warde','MED',1,'N07','RÉVISÉ (manuel) : N07 « meer waarde aan de rapporten » (1 contexte) + ordre exact : 135: waar < waarde < 137: waarheid'),
 '488':('syn','MED',2,'N01 T0167','RÉVISÉ (manuel) : N01 « zyne geheime », T0167 « bedagt zyn » ; flexion incertaine'),
 '843v':('versoek','LOW',0,'','DÉDUIT DE L\'ORDRE seulement : 835v vernemen < x < 853v -vloed ; aucun témoin positionnel'),
 '511=':('ko-','LOW',1,'N02','CONJECTURE : N02 om-ge-[511= 447= 293=] = « omgekogt » (non ancré à droite) + ordre 510= kennen < x < 512= -komen'),
 '525=':('-o-','LOW',1,'N04','CONJECTURE : N04 « Kockeritz » = 429= 525= 992 355= 851~ 887~ 415v, découpage supposé K-O-CK-E-R-I-TZ (7 groupes)'),
 '648=':('<nul>','LOW',1,'T0174','CONJECTURE : T0174 « …werken [648=] Hy heeft » = ponctuation chiffrée (1 contexte)'),
 '195v':('het','LOW',3,'N10 T0135 T0139','3 contextes compatibles « het is… » non ancrés ; L0127 et T0156 discordants'),
}
for c,v in MAN.items():
    old=key.get(c); key[c]=v[:4]+(v[4]+(' || auto: %s %s'%(old[0],old[1]) if old else ''),)
order={'':0,'+':1,'=':2,'~':3,'v':4,':':5,'"':6,'-':7,'.':8}
codes=sorted(key,key=lambda c:(order.get(sp(c)[1],9),sp(c)[0]))
with open('KEY-PROPOSAL.tsv','w',encoding='utf-8') as f:
    f.write('code\tvaleur\tconfiance\tnb_temoins\tlettres_temoins\tnote\n')
    for c in codes: f.write('\t'.join([c,key[c][0],key[c][1],str(key[c][2]),key[c][3],key[c][4]])+'\n')
json.dump([dict(code=c,valeur=key[c][0],confiance=key[c][1],nb_temoins=key[c][2],lettres_temoins=key[c][3].split(),note=key[c][4]) for c in codes],open('KEY-PROPOSAL.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
with open('KEY-PROPOSAL-HIGH.tsv','w',encoding='utf-8') as f:
    f.write('code\tvaleur\tconfiance\tnb_temoins\tlettres_temoins\tnote\n')
    for c in codes:
        if key[c][1]=='HIGH': f.write('\t'.join([c,key[c][0],key[c][1],str(key[c][2]),key[c][3],key[c][4]])+'\n')
pickle.dump(key,open('key_final.pkl','wb'))
print(collections.Counter(v[1] for v in key.values()))
# alignement L0127 et N10
for name,G,oc,W in OC:
    if name in('L0127','N10'):
        with open(f'{name}-align-propose.tsv','w',encoding='utf-8') as f:
            f.write('pos\tcode\tvaleur\tconfiance\tnote\n')
            for i,c,s,lb,rb,m,pin in oc:
                v=('' if lb else '-')+s+('' if rb else '-') if s else '<nul>'
                f.write(f"{i+1}\t{c}\t{v}\t{'HIGH' if (pin and m) else ('MED' if (pin or m) else 'LOW')}\t{'ancré des deux côtés' if pin else ''}{' ; valeur déjà attestée' if m else ''}\n")
# structure
print('633v',key.get('633v'), '120~',key.get('120~'))
rnd=random.Random(1)
def spear(xs,ys):
    def rk(a):
        o=sorted(range(len(a)),key=lambda i:a[i]); r=[0]*len(a)
        for k,i in enumerate(o): r[i]=k
        return r
    a=rk(xs); b=rk(ys); n=len(a); ma=sum(a)/n
    return sum((x-ma)*(y-ma) for x,y in zip(a,b))/sum((x-ma)**2 for x in a)
FW=set('de het en te van dat is den op syn der in dese die niet men ik hy sy wy my u om so als met an by dor tot ok nog sig er of want dan ter des'.split())
for mk in ['','+','=','~','v',':','"']:
    it=[(sp(c)[0],v[0].strip('-')) for c,v in key.items() if sp(c)[1]==mk and v[1] in('HIGH','MED') and v[0]!='<nul>' and len(v[0].strip('-'))>=4 and ' ' not in v[0] and v[0].strip('-') not in FW]
    if len(it)<8: print(repr(mk),'n',len(it)); continue
    xs=[a for a,b in it]; ys=[b for a,b in it]; r=spear(xs,ys); pm=[]
    for _ in range(300):
        z=ys[:]; rnd.shuffle(z); pm.append(spear(xs,z))
    pm.sort(); ini=collections.Counter(b[0] for a,b in it).most_common(6)
    print(repr(mk),'codes',sum(1 for c in key if sp(c)[1]==mk),'n',len(it),'rho %.3f'%r,'perm95 %.3f max %.3f'%(pm[284],pm[-1]),'initiales',ini)
hom=collections.defaultdict(list)
for c,v in key.items():
    if v[1]=='HIGH': hom[v[0]].append(c)
print('HOMOPHONES HIGH:',' ; '.join(f"{k}:{len(v)}" for k,v in sorted(hom.items(),key=lambda x:-len(x[1]))[:22]))
print('NULS:',' '.join(f"{c}({v[1][0]}{v[2]})" for c,v in key.items() if v[0]=='<nul>' and v[1] in('HIGH','MED')))
