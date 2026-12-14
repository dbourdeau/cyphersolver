# measure2.py T-1704.txt KEY-ALL.json PAGES : MESURE UNIQUE n° 2 pré-enregistrée (PREREG-T1704.md), unité 262116
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from metric import *
T,K=sys.argv[1],sys.argv[2]; RES=sys.argv[3].split(',')
key=json.load(open(K))
P=load_passages(T,['transcription/g2'],set(RES))
S,M=score_align(P,key)
W=[score_align(P,w)[0] for w in witnesses(key,200,20261202)]
wmax=max(W); wmoy=sum(W)/len(W)
cov=sum(1 for pg in P for c in P[pg][0] if c in key)/sum(len(P[pg][0]) for pg in P)
print(f'pages presentes: {sorted(P)} ; lettres de glose: {sum(len(P[p][1]) for p in P)}')
print(f'S = {S:.4f} (M={M} car.) ; temoins max {wmax:.4f} moy {wmoy:.4f} ; couverture groupes {cov:.3f}')
print('critere S>=0.85 et S>=wmax+0.30 :', 'PASS' if (S>=0.85 and S>=wmax+0.30) else 'FAIL')
for pg in RES:
    if pg in P:
        s,m=score_align({pg:P[pg]},key); print(pg, f'{s:.3f}', m, 'groupes',len(P[pg][0]))
