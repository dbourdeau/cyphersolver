# posthoc_fusion.py : APRÈS la mesure n° 2, descriptif non décisif — clés 1700 seule, 1705 seule, fusions, sur 262116
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from metric import *
H=json.load(open('key/KEY-ALL.json')); S0=json.load(open('../stoecken-1700/measure/KEY-ALL.json'))
S0={k:norm(v) for k,v in S0.items() if isinstance(v,str) and norm(v)}
pages=set('k044g,k044d,k045g,k045d,k046g,k060g,k060d,k072g'.split(','))
P=load_passages('transcription/T-1704.txt',['transcription/g2'],pages)
for name,K in [('1700 seule',S0),('fusion 1705>1700',{**S0,**H}),('fusion 1700>1705',{**H,**S0})]:
    s,m=score_align(P,K); W=max(score_align(P,w)[0] for w in witnesses(K,20,3))
    cov=sum(1 for pg in P for c in P[pg][0] if c in K)/sum(len(P[pg][0]) for pg in P)
    print(f'{name}: {len(K)} codes ; S={s:.4f} (M={m}) ; couverture {cov:.3f} ; témoins (20) max {W:.3f}',flush=True)
