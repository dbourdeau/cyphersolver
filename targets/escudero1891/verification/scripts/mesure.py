# Étape 5 du PROTOCOLE-CLAIR-CONNU-1 : UNE mesure (6043+6047 = un seul test). python3 -I mesure.py
import sys,json,random,os
sys.path.insert(0,'/Users/bdudout/Documents/cypher/dechiffrements-europe/reyes-diaz-1890/1460-libres/escudero-clair-connu-1/scripts')
from commun import *
OUT=C+'data/mesure.json'
assert not os.path.exists(OUT),'mesure déjà faite : une seule mesure'
cv=json.load(open(C+'data/couverture.json'))
if cv['total']['couverture']<0.60: print('couverture insuffisante : pas de mesure'); sys.exit()
T=table(); L=get_lm(); NW=2000; MARGE=0.30; SEUIL=-1.9692-0.80
F={c:flux(c) for c in SHA}
def runs_of(Fx,Tx): return [r for c in SHA for r in suites(Fx[c],Tx)]
R=runs_of(F,T); S,nq=score(R,L)
res={'S':S,'quadrigrammes':nq,'lettres':sum(map(len,R))}
if res['lettres']<12: res['resultat']='non testable (< 12 lettres en suites >= 4)'; json.dump(res,open(OUT,'w'),indent=1); print(res); sys.exit()
# W1 : 2 000 tables de même forme (valeurs permutées entre groupes connus), flux réels
gk=sorted(g for g,v in T.items() if v!='?'); rng=random.Random(6053); w1=[]
for _ in range(NW):
    v=[T[g] for g in gk]; rng.shuffle(v); Tx=dict(T); Tx.update(zip(gk,v)); w1.append(score(runs_of(F,Tx),L)[0])
# W2 : même table et même lecture sur 2 000 textes aux positions de groupes mélangées (mots clairs à leur place)
w2=[]
for i in range(NW):
    rng=random.Random(1892000+i); Fx={}
    for c in SHA:
        idx=[j for j,t in enumerate(F[c]) if t[0]=='g']; gs=[F[c][j] for j in idx]; rng.shuffle(gs)
        lst=list(F[c])
        for j,t in zip(idx,gs): lst[j]=t
        Fx[c]=lst
    sc=score(runs_of(Fx,T),L)[0]; w2.append(sc if sc==sc else -99.0)
def st(ws):
    m=sum(ws)/len(ws); sd=(sum((w-m)**2 for w in ws)/len(ws))**.5
    return {'moy':round(m,4),'sd':round(sd,4),'max':round(max(ws),4),'marge':round(S-max(ws),4),'rang':1+sum(w>=S for w in ws),'z':round((S-m)/sd,2) if sd else None}
res.update({'S':round(S,4),'W1':st(w1),'W2':st(w2)})
res['C2']=S>=SEUIL; res['C1']=res['W1']['marge']>=MARGE and res['W2']['marge']>=MARGE
res['resultat']='succès' if res['C1'] and res['C2'] else 'échec'
res['dechiffre']={c:' '.join((T[t[1]] if couvert(t,T) else ('['+t[1]+']' if t[0]=='c' else '‹'+('?' if t[2] else '·')+'›')) for t in F[c]) for c in SHA}
json.dump(res,open(OUT,'w'),indent=1,ensure_ascii=False); print(json.dumps({k:v for k,v in res.items() if k!='dechiffre'},ensure_ascii=False))
