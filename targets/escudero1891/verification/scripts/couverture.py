# Étape 4 du PROTOCOLE-CLAIR-CONNU-1 : couverture de la table gelée sur 6043/6047. N'affiche que des nombres. python3 -I couverture.py
import sys,json
sys.path.insert(0,'/Users/bdudout/Documents/cypher/dechiffrements-europe/reyes-diaz-1890/1460-libres/escudero-clair-connu-1/scripts')
from commun import *
T=table(); out={}
tg=tc=0
for c in SHA:
    g=[t for t in flux(c) if t[0]=='g']; k=sum(couvert(t,T) for t in g)
    out[c]={'groupes':len(g),'couverts':k,'couverture':round(k/len(g),3),'lettres_en_suites_4':sum(map(len,suites(flux(c),T)))}
    tg+=len(g); tc+=k
out['total']={'groupes':tg,'couverts':tc,'couverture':round(tc/tg,3)}
out['decision']='mesure autorisée' if tc/tg>=0.60 else 'couverture insuffisante'
json.dump(out,open(C+'data/couverture.json','w'),indent=1,ensure_ascii=False); print(json.dumps(out,ensure_ascii=False))
