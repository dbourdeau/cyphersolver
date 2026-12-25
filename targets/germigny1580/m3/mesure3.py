# usage: mesure3.py outils cle V reference ; alignement semi-global LIGNE PAR LIGNE
import sys,re,random,unicodedata,json
import numpy as np
sys.path.insert(0,sys.argv[1])
from dec import cle,lignes
k=cle(sys.argv[2]); T=lignes(sys.argv[3])
raw="\n".join(l for l in open(sys.argv[4],encoding="utf-8").read().split("\n") if not l.startswith("#"))
def norm(s):
    s=re.sub(r"V\.\s*M\.?","vostremaieste",s); s=re.sub(r"-\s*\n\s*","",s)
    s=unicodedata.normalize("NFD",s.lower()); s="".join(c for c in s if "a"<=c<="z")
    return s.replace("j","i").replace("v","u").replace("y","i")
C=np.frombuffer(norm(raw).encode(),dtype=np.uint8)
def ed(s):
    prev=np.zeros(len(C)+1,dtype=np.int32); idx=np.arange(len(C)+1)
    for i,ch in enumerate(s.encode()):
        cur=np.empty_like(prev); cur[0]=i+1
        cur[1:]=np.minimum(prev[1:]+1,prev[:-1]+(C!=ch))
        prev=np.minimum.accumulate(cur-idx)+idx
    return int(prev.min())
def score(k):
    e=n=0; d={}
    for i,t in T:
        s=norm("".join(k.get(x.strip("?"),"") for x in t)); x=ed(s) if s else 0; e+=x;n+=len(s); d[i]=(round(1-x/max(1,len(s)),3),len(s))
    return 1-e/max(1,n),d
r,d=score(k); random.seed(20261223); W=[]; ks=list(k)
for _ in range(200):
    v=[k[a] for a in ks]; random.shuffle(v); W.append(score(dict(zip(ks,v)))[0])
W.sort()
print(json.dumps(dict(exactitude=round(r,4),temoin_max=round(W[-1],4),temoin_median=round(W[100],4),n_temoins=200,signes=sum(len(t) for _,t in T),lettres=sum(x[1] for x in d.values()),longueur_reference=len(C),reussite=bool(r>=.85 and r>=W[-1]+.30),lignes=d)))
