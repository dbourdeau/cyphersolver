# calib.py : validation croisée (entraînement seul) — une page laissée de côté, clé construite sur les autres, S par measure.score_align
import sys,os,json,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from metric import *
T='transcription/T-TRAIN.txt'; gd=['transcription/gA','transcription/gB']
G={}
for d in gd: G.update(read_gloss(d))
pages=sorted(set(page(l) for l in G))
for out in sys.argv[1].split(','):
    tr=set(pages)-{out}
    cnt=collections.defaultdict(collections.Counter)
    for lid,segs in G.items():
        if page(lid) not in tr: continue
        for s in segs:
            if s[0]!='CLEAR' and s[1] and len(s[0])==1: cnt[s[0][0]][norm(s[1])]+=1
    init={c:ct.most_common(1)[0][0] for c,ct in cnt.items() if c!='X' and ct.most_common(1)[0][0]}
    key,_,_=build_key(load_passages(T,gd,tr),init)
    P=load_passages(T,gd,{out}); S,M=score_align(P,key)
    W=[score_align(P,w)[0] for w in witnesses(key,50,1)]
    print(out,f'S={S:.3f} M={M} wmax={max(W):.3f}',flush=True)
