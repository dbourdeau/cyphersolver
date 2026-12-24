# cle v2 : table corrigee a la main d'apres align4 (corps, A, B, C et D). NON TESTEE.
import sys,collections; import os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+"/../../scripts"]
from base import *; from seed2 import LET
W="""100=aen 103=al 104=alle 105=alleen 108=als 112=binnen 113=boven 114=buyten 118=connen 119=coningh 121=dan 122=daer 123=dat 124=de 125=den 126=der 127=des 128=dese 129=deser 130=die 131=dien 132=doch 134=door 136=een 137=eenig 139=een 140=eerder 141=en 142=ende 143=haer 144=geene 149=haer 152=heeft 153=hem 155=het 156=hoog 158=hooghstgedachte 160=hy 164=in 165=inde 166=indien 167=maer 170=mede 174=met 176=minste 178=moeten 179=mogen 180=mochte 181=nae 184=niet 189=ofte 190=onder 194=op 195=opdat 196=over 197=sal 198=sullen 199=syn 200=syne 201=sigh 202=self 203=selve 204=sy 206=te 207=tegens 208=ten 209=ter 210=tot 211=tusschen 212=van 213=vande 215=veel 217=voor 218=voors 223=waren 224=wat 225=wille 226=wel 227=werde 228=werden 229=wesen 235=willen
299=actien 317=geadmitteert 336=aengaen 360=nademael 369=aental 375=aengewent 377=afbreuck 412=ageren 451=alliantie 453=defensivealliantie 454=offensiveendedefensivealliantie 475=ander 476=andere 477=andersints 504=geapprobeert 531=articul 532=articulen 559=attacqueren 564=geattenteert 658=behooren 660=behoorlick 661=behoude 689=beletten 696=beloven 727=bequam 736=bereycken 765=besorgen 774=bestendig 810=bevorderen 817=bevryden 871=blyven 905=breeckelick 906=brengen 907=gebracht 935=byspringen 980=cesseren
a5=churfurst a22=oo a26=comen a51=communicatie a83=concerteren a95=concurrentie a125=conform a126=conformite a188=contenteren a196=continueren a199=contraheren a202=contrah a211=contribueren a241=correspondentie a419=destructie a439=dienen a523=diversie a530=doen a531=gedaen a534=doenlick a569=duyren a572=duyren a591=eenig a592=eenighsints a595=eerste a598=eerste a608=effect a610=effective a612=efficacieus a619=eligeren a620=geeligeert a621=electie a641=geemployeert a660=coninckvanengelandt a843=eyndigen a845=eynde a932=fondament a946=gaen a953=guarnisoen a954=geallieerde a991=gelieven
b2=gelyck b12=gemeen b40=gesaementlick b49=getrouw b54=gevalle b58=geven b59=gevalle b66=gewelt b86=goede b142=handt b148=handelinge b168=heer b169=heeren b175=helpen b185=herstelt b187=hertogh b196=hoedaenigh b205=hooch b206=hooge b220=gehouden b224=huys b234=haerhoogmog b247=jalousies b312=indracht b340=ingredienten b354=geinsereert b364=instantien b371=instructie b455=keyser b456=roomskeyserlyckemayt b458=synekeyserlyckemayt b460=ryck b495=krachtig b498=krenckinge b546=leggen b556=leyden b610=lyden b621=gemaeckt b625=maenden b628=mainteneren b633=macht b638=mainteneren b644=malcanderen b687=meeste b692=melden b722=middelen b731=militie b742=minnelick b763=missive b775=mitsgaders b786=monarchie b807=munster b846=naest b860=heerenstatengenerael b875=negotiatie b877=genomen b885=niemant b904=noden b936=observantie b961=officie b984=onderhouden b987=onderlinge
c80=ooghwit c86=oorlogh c121=opposeren c128=oprecht c130=oprecht c162=overleggen c184=ouvertures c189=paerde c212=parthie c253=perpetuel c259=persuaderen c389=pretext c561=geratificeert c601=reden c605=geredresseert c635=rechten c739=gerequireert c878=ryck c887=sake c902=schade c925=sonderen c961=secreet c977=seggen c980=gesonden c987=separeren c990=separaet
d122=spreecken d29=gesloten d46=soecken d75=sonder d77=soodanig d93=spaigne d94=coninckvanspaigne d129=staet d130=staten b21=generael d131=staen d142=gestelt d143=stellinge d164=stipuleren d210=successie d215=sulck d217=sulx d293=tasten d298=geteeckent d300=jegenwoordig d308=termen d310=getermineert d338=trachten d343=tractaet d367=treden d371=getroffen d394=trouw d400=turck d401=turckschenkeyser d403=turckschen d405=twee d410=tydt d415=tydt d416=tyden d431=vallen d434=gevalle d458=velt d521=vereenighdenederlanden d555=verhandelt d584=verliesen d605=vermogen d645=verseeckerheyt d655=versocht d774=vougen d781=voeren d796=volgen d800=volgen d812=voorgaen d845=voorvallen d861=vranckryck d868=vrede d874=vrese d885=vruntschap d889=vryheden d900=vyandt d930=uytterste d938=uytwerckelick d976=wapenen d977=wapenen d986=sootewateralstelande d987=wederom d988=wedersyden d992=weeren
f1=wegen f2=welcke f6=welvaren f22=werelt f79=yder"""
K=dict(LET); K.update(x.split('=') for x in W.split()); K.pop('a595')
SLIP={'107':'tegens','187':'sal'}   # 0182D 24, 0182G 8 : fautes probables pour 207, 197
occ=collections.Counter(); 
for p,n,r in lines():
    for k,v in toks(r):
        if k=='C': occ[v]+=1
D={v for p,n,r in lines() if p=='0184D' for k,v in toks(r) if k=='C'}; ND={v for p,n,r in lines() if p!='0184D' for k,v in toks(r) if k=='C'}
def grade(g):
    if g in 'qlh': return 'once'
    if g in ('139','140','a569','b59','143'): return 'doubtful'
    if g in LET and not occ[g]: return 'inferred from block'
    return 'once' if occ[g]==1 else 'more than once'
def key():
    k=dict(K); k.update(SLIP); return k
if __name__=='__main__':
    k=key()
    so=lambda g:(0 if g.isdigit() else 1 if len(g)==1 else 2, g[0] if not g.isdigit() else '', int(re.sub(r'\D','',g) or 0))
    with open('key_v2.tsv','w') as f:
        f.write('group\tvalue\toccurrences\tgrade\tsource\n')
        for g in sorted(k,key=so):
            src='slip of the clerk, probably' if g in SLIP else 'annex D only' if g in D-ND else 'body, A-C' if g in ND and g not in D else 'body, A-C and D' if occ[g] else '-'
            f.write(f'{g}\t{k[g]}\t{occ[g]}\t{grade(g)}\t{src}\n')
    miss=[g for g in occ if g not in k]; print('sans valeur',miss,'| valeurs jamais vues',[g for g in k if not occ[g] and g not in LET])
    with open('decryption_v2.txt','w') as f:
        for p,n,r in lines(): f.write((f'{p} {n} '+' '.join('{'+v+'}' if t=='W' else k.get(v,f'<{v}>') for t,v in toks(r))).rstrip()+'\n')
    print(len(k),'entrees',sum(occ.values()),'groupes',len(occ),'distincts')
