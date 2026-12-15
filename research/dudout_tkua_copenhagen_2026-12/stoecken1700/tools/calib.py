import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from metric import *
import collections
T=sys.argv[1]; pages=open(sys.argv[2]).read().strip().split(',')
init_all=json.load(open(sys.argv[3]))
for p in pages:
    tr=set(pages)-{p}
    # init sans la page p
    cnt=collections.defaultdict(collections.Counter)
    for d in ('gA','gB','gC'):
        for lid,segs in read_gloss(d).items():
            if page(lid) not in tr: continue
            for s in segs:
                if s[0]!='CLEAR' and s[1] and len(s[0])==1: cnt[s[0][0]][norm(s[1])]+=1
    init={c:ct.most_common(1)[0][0] for c,ct in cnt.items() if c!='X'}
    P=load_passages(T,['gA','gB','gC'],tr); key,_,_=build_key(P,init)
    segs=segs_restricted(['gA','gB','gC'],{p},key); r,n=score_restricted(segs,key)
    Pp=load_passages(T,['gA','gB','gC'],{p}); f=score_full(Pp,key)
    W=witnesses(key,50); wr=max(score_restricted(segs,w)[0] for w in W) if segs else float('nan')
    wf=max(score_full(Pp,w) for w in W)
    print(f'{p}\trestr {r:.3f} (n={n}) wmax {wr:.3f}\tfull {f:.3f} wmax {wf:.3f}',flush=True)
