# MESURE UNIQUE sur P112 (étape 4). Ne PAS lancer avant PREREG.sha256. python3 -I -B mesure.py
import sys,json,hashlib
sys.path.insert(0,'.')
from lib import *
R='../lecture/'
X,Y,MINK=0.45,0.15,10
for f,h in (('lecteurA/P112.txt','a112e533d6b2ee5467fdef32779fac7c14f8073e71e88aaf202e50a085385c51'),('lecteurB/P112.txt','80796dbbe20350ac43c0c5f89648a7cfdf1b62c03d3ff9ca90b9afcbc80aaa44')):
    assert hashlib.sha256(open(R+f,'rb').read()).hexdigest()==h,f
t=json.load(open('sortie/table_apprise.json'));w,l=t['words'],t['letters']
ga=parse(R+'lecteurA/P112.txt');gb=parse(R+'lecteurB/P112.txt')
test=agreed_groups(ga,gb)
print('groupes A',len(ga),'B',len(gb),'groupes mesures',len(test),'nombres',sum(len(g['nums']) for g in test))
for g in test:
    k=len(g['nums']);pred=[]
    for n in g['nums']:
        pred.append(w.get(n, l.get(n,'_')) if k==1 else (l.get(n) or ('<'+w[n]+'>' if n in w else '_')))
    print(f"P112.g{g['g']} gloss={g['gloss']} nums={'.'.join(g['nums'])} pred={'|'.join(pred)}")
kn,c,tot=score(w,l,test)
acc=c/kn if kn else float('nan')
ws=witnesses(w,l,test);wr=[a_c/a_k if a_k else 0 for a_k,a_c,_ in ws]
mx=max(wr);rang=sum(1 for x in wr if x>=acc)
print(f'connus={kn}/{tot} correct={c} accord={acc:.3f} couverture={kn/tot:.3f}')
print(f'temoins(200, graine 20261221): max={mx:.3f} moy={sum(wr)/200:.3f} nb>=reel={rang}')
ok=(kn>=MINK) and acc>=X and acc>=mx+Y
print('CRITERE X=%.2f Y=%.2f minK=%d ->'%(X,Y,MINK),'ATTEINT' if ok else ('NON ATTEINT' if kn>=MINK else 'NON CONCLUANT (trop peu de nombres connus)'))
