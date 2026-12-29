import json,sys,collections,glob
from vlib import OCC,NEW
R=[json.load(open(f,encoding='utf-8')) for f in sorted(glob.glob('vd_%s*.json'%sys.argv[1]))];N=sum(max(len(v) for v in r.values()) for r in R)
print('runs',N)
for w in sorted(OCC,key=lambda w:-len(OCC[w])):
    v=[x for r in R for x in r.get(w,[])]
    if len(OCC[w])<3:continue
    c=collections.defaultdict(list);[c[a].append(m) for a,m in v];o=sorted(c.items(),key=lambda t:-len(t[1]))
    print('%-6s %2d %-12s'%(w,len(OCC[w]),NEW.get(w,'')),' '.join('%s x%d(%.0f)'%(a,len(m),sum(m)/len(m)) for a,m in o[:6]))
