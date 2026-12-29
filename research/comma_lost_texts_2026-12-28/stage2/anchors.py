# locate openings of extant classical works in the cached text (training set for style + control for "unique")
import sys,types,json,glob,re,numpy as np
from concurrent.futures import ProcessPoolExecutor
A="""off|P|quamquam te marce fili annum iam audientem cratippum idque athenis abundare oportet praeceptis
livy|P|facturusne operae pretium sim si a primordio urbis res populi romani perscripserim nec satis scio
caes|P|gallia est omnis divisa in partes tres quarum unam incolunt belgae aliam aquitani tertiam qui ipsorum lingua
cat|P|omnis homines qui sese student praestare ceteris animalibus summa ope niti decet ne vitam silentio transeant
jug|P|falso queritur de natura sua genus humanum quod imbecilla atque aevi brevis forte potius quam virtute regatur
senep|P|ita fac mi lucili vindica te tibi et tempus quod adhuc aut auferebatur aut subripiebatur aut excidebat collige
quint|P|post impetratam studiis meis quietem quae per viginti annos erudiendis iuvenibus impenderam
tusc|P|cum defensionum laboribus senatoriisque muneribus aut omnino aut magna ex parte essem aliquando liberatus
deor|P|cogitanti mihi saepe numero et memoria vetera repetenti perbeati fuisse quinte frater illi videri solent
suet|P|annum agens sextum decimum patrem amisit sequentibusque consulibus flamen dialis destinatus
plin|P|frequenter hortatus es ut epistulas si quas paulo curatius scripsissem colligerem publicaremque
valm|P|urbis romae exterarumque gentium facta simul ac dicta memoratu digna quae apud alios latius diffusa sunt
just|P|principio rerum gentium nationumque imperium penes reges erat quos ad fastigium huius maiestatis non ambitio popularis
mil|P|etsi vereor iudices ne turpe sit pro fortissimo viro dicere incipientem timere minimeque deceat
catil|P|quo usque tandem abutere catilina patientia nostra quam diu etiam furor iste tuus nos eludet
inv|P|saepe et multum hoc mecum cogitavi bonine an mali plus attulerit hominibus et civitatibus copia dicendi
aen|V|arma virumque cano troiae qui primus ab oris italiam fato profugus laviniaque venit litora
met|V|in nova fert animus mutatas dicere formas corpora di coeptis nam vos mutastis et illas
luc|V|bella per emathios plus quam civilia campos iusque datum sceleri canimus populumque potentem
theb|V|fraternas acies alternaque regna profanis decertata odiis sontesque evolvere thebas"""
f=types.ModuleType('frags');f.F=[(a,b,'',c) for a,b,c in(l.split('|') for l in A.split('\n'))];sys.modules['frags']=f
import m
def go(c):
    a=np.fromfile(c[:-5]+'.bin',np.uint8);r=[]
    m.norm=lambda t:t
    for x in json.load(open(c,encoding='utf8')):
        if 'French' in (x['lang'] or ''):continue
        s=a[x['start']:x['start']+x['n']].tobytes().decode()
        for h in m.scan(s,thr=74)[1]:
            if h[0][:2]!='N_':r.append(dict(id=h[0],kind=h[1],score=h[3],pos=h[4],file=x['file'],off=x['off'],ms=x['ms']))
    return r
if __name__=='__main__':
    out=[]
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(go,sorted(glob.glob('norm/*.json'))):out+=r
    json.dump(out,open('anchors.json','w',encoding='utf8'),ensure_ascii=False)
    import collections;print(len(out),collections.Counter(x['id'] for x in out))
