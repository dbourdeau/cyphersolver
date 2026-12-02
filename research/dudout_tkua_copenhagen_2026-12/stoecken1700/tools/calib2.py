import sys,os,json,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from metric import *
T=sys.argv[1]; pages=open(sys.argv[2]).read().strip().split(',')
for p in sys.argv[3].split(','):
    tr=set(pages)-{p}
    cnt=collections.defaultdict(collections.Counter)
    for d in ('gA','gB','gC'):
        for lid,segs in read_gloss(d).items():
            if page(lid) not in tr: continue
            for s in segs:
                if s[0]!='CLEAR' and s[1] and len(s[0])==1: cnt[s[0][0]][norm(s[1])]+=1
    init={c:ct.most_common(1)[0][0] for c,ct in cnt.items() if c!='X'}
    P=load_passages(T,['gA','gB','gC','gD'],tr); key,_,_=build_key(P,init)
    Pp=load_passages(T,['gA','gB','gC','gD'],{p}); a,M=score_align(Pp,key)
    ws=[score_align(Pp,w)[0] for w in witnesses(key,20)]
    print(f'{p}\talign {a:.3f} M={M} wmax {max(ws):.3f} wmoy {sum(ws)/len(ws):.3f}',flush=True)
