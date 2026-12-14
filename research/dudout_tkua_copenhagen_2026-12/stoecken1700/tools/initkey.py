import sys,os,json,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
pages=set(sys.argv[2].split(','))
cnt=collections.defaultdict(collections.Counter)
for d in ('gA','gB','gC'):
    for lid,segs in read_gloss(d).items():
        if page(lid) not in pages: continue
        for s in segs:
            if s[0]!='CLEAR' and s[1] and len(s[0])==1: cnt[s[0][0]][norm(s[1])]+=1
init={c:ct.most_common(1)[0][0] for c,ct in cnt.items() if c!='X'}
json.dump(init,open(sys.argv[1],'w'),ensure_ascii=False,indent=0,sort_keys=True); print(len(init))
