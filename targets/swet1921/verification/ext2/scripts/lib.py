import sys,re,random,json
sys.dont_write_bytecode=True
sys.path.insert(0,'/Users/bdudout/Documents/cypher/_shared/cyphersolver/targets/swet1921')
import numpy as np
from collections import defaultdict
import indicators as I
from replay import KEY, invert
TABLE=I.score_table()
BANK=I.BANK
ROOT='/Users/bdudout/Documents/cypher/dechiffrements-europe/swet1921-ext2'
CFG=json.load(open(ROOT+'/scripts/config.json'))
def groups(n):
    g=" ".join(l for l in open(f'{ROOT}/data/{n}.txt') if not l.startswith('#')).split()
    for k in sorted(CFG.get(n,{}).get('del',[]),reverse=True): del g[k-1]   # 1-based, opener = 1
    return g
def body(n):
    f=groups(n)[1:]
    return [v[:2]+v[3:] if i<10 else v for i,v in enumerate(f) if i not in (len(f)-3,len(f)-2)]
def shuf(a,draw,tag):
    rng=random.Random(f"swet-ext2/{tag}/{draw}")
    classes=defaultdict(list)
    for i in range(1,len(a)-1):
        if a[i] not in (a[i-1],a[i+1]): classes[re.sub("[0-9]","_",a[i])].append(i)
    b=a[:]
    for ids in classes.values():
        for _ in range(50):
            for i,j in zip(ids,rng.sample(ids,len(ids))): b[i]=a[j]
            if all(b[i] not in (b[i-1],b[i+1]) for i in ids): break
        else:
            for i in ids: b[i]=a[i]
    return b
def tape(digits,order,fill):
    return [t[2] for t in invert([(v,"") for v in digits],order,fill)]
def score(signs,start=0):
    z=np.array([100,100]+[int(x) if x.isdigit() else 100 for x in signs])
    v=TABLE[z[:-2],z[1:-1],z[2:]]
    return float(v[start:].mean(dtype='f8'))
def text(signs):
    return "".join(KEY.get(s,"?") if s.isdigit() else "?" for s in signs)
