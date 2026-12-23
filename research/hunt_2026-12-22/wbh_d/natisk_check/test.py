"""Test each unglossed sheet against the frozen NATISK pair table (targets/natisk1920/frozen/key.json) at all 100 shifts.
Coverage = pairs that have a value in the table. A true shift stands far above the others."""
import json,re,random,sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf8"); H=Path(__file__).resolve().parent
K=json.loads((H.parents[3]/"targets/natisk1920/frozen/key.json").read_text(encoding="utf8"))["after_gloss"]
T=set(int(k) for k in K); X={**{int(k):v for k,v in K.items()},13:"ф",28:"в",48:"в",7:"е",85:"н",54:"г",68:"у"}
def segs(rows):
    for r in rows:
        for s in r.split("/"):
            d=re.sub(r"\D","",s)
            if len(d)>=5: yield d
def pairs(d,ph): return [int(d[i:i+2]) for i in range(ph,len(d)-1,2)]
def cov(S,sh,ext=False):
    t=X if ext else T; n=c=0
    for d in S:
        a=max((pairs(d,ph) for ph in(0,1)),key=lambda p:sum((x+sh)%100 in t for x in p)/len(p)); n+=len(a); c+=sum((x+sh)%100 in t for x in a)
    return c/n,n
sheets={}
for l in (H/"sheets.txt").read_text(encoding="utf8").splitlines():
    if l.startswith("#") or not l.strip(): continue
    if l[0]=="[": cur=l.strip("[]"); sheets[cur]=[]
    else: sheets[cur].append(l)
rnd=random.Random(1)
for name,rows in sheets.items():
    S=list(segs(rows)); r=sorted(((cov(S,s)[0],s) for s in range(100)),reverse=True)
    n=cov(S,0)[1]; sh=r[0][1]
    ctl=max(max(cov(["".join(rnd.sample(d,len(d))) for d in S],s)[0] for s in range(0,100,1)) for _ in range(3))
    print(f"\n## {name}: {n} pairs; best shift {sh} covers {r[0][0]:.0%}; next shift {r[1][1]} {r[1][0]:.0%}; shuffled digits best {ctl:.0%}")
    if "-t" in sys.argv:
        for d in S:
            ph=max((0,1),key=lambda q:sum((x+sh)%100 in T for x in pairs(d,q))/len(pairs(d,q)))
            print("  ","".join(X.get((x+sh)%100,"_") for x in pairs(d,ph)))
