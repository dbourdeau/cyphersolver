# S2-BC test 1 controls: key A v1.1 applied to hands B and C under system A's structure. Same metric as S2-01/02. 5,000 key shuffles at seeds 20261112 and 7.
from pathlib import Path
_HERE = Path(__file__).resolve().parent
import sys,random,json,os
sys.path.insert(0,str(_HERE.parents[4])); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lang import lm
import test_keyA as t
import glob
m=lm.load('it-cinquecento'); key={k:v.split(' ')[0].split('/')[0] for k,v in t.key.items()}
def words(f):
    toks,odd=t.units(f); ws=[];w=[];i=0
    import re
    while i<len(toks):
        x=toks[i]
        if x in('/','|','.',':') or x.endswith('!'):
            if x!='|' and w: ws.append(w); w=[]
            i+=1; continue
        c=x.replace('?','')
        if len(c)==2 and c[0]=='9' and i+1<len(toks) and re.fullmatch(r'\d\d\??',toks[i+1]): c=c+toks[i+1].replace('?',''); i+=1
        w.append(c); i+=1
    if w: ws.append(w)
    return ws
def score(ws,k):
    tx=lm.norm(' '.join(x for x in (''.join(k.get(c,'') for c in w).lower() for w in ws) if x),'early'); return m.per_char(tx)
def shuf(rng):
    k2=[c for c in key if len(c)==2]; k4=[c for c in key if len(c)==4]; v2=[key[c] for c in k2]; v4=[key[c] for c in k4]; rng.shuffle(v2); rng.shuffle(v4)
    k=dict(zip(k2,v2)); k.update(zip(k4,v4)); return k
res={}
for f in sorted(glob.glob(sys.argv[2]+'/R*.txt')):
    ws=words(f); true=score(ws,key); o={'true':round(true,4)}
    for seed in (20261112,7):
        rng=random.Random(seed); sc=[score(ws,shuf(rng)) for _ in range(5000)]
        o['seed_%d'%seed]={'max':round(max(sc),4),'mean':round(sum(sc)/5000,4),'rank_of_true':1+sum(1 for s in sc if s>true)}
    res[os.path.basename(f)[:5]]=o; print(os.path.basename(f)[:5],json.dumps(o),flush=True)
json.dump(res,open('controls_keyA.json','w'),indent=1)
