import sys,re,random,unicodedata,json
import numpy as np
sys.path.insert(0,sys.argv[1])
from dec import cle,lignes
k=cle(sys.argv[2]); T=lignes(sys.argv[3])
raw=open(sys.argv[4],encoding="utf-8",errors="ignore").read().split("\n")[63516:63792]
def norm(s):
    s=re.sub(r"V\.\s*M\.?","vostremaieste",s); s=re.sub(r"-\s*\n\s*","",s)
    s=unicodedata.normalize("NFD",s.lower()); s="".join(c for c in s if "a"<=c<="z")
    return s.replace("j","i").replace("v","u").replace("y","i")
C=np.frombuffer(norm("\n".join(raw)).encode(),dtype=np.uint8)
def ed(s):  # distance semi-globale (bords du clair libres)
    prev=np.zeros(len(C)+1,dtype=np.int32); idx=np.arange(len(C)+1)
    for i,ch in enumerate(s.encode()):
        cur=np.empty_like(prev); cur[0]=i+1
        cur[1:]=np.minimum(prev[1:]+1,prev[:-1]+(C!=ch))
        cur=np.minimum.accumulate(cur-idx)+idx; prev=cur
    return int(prev.min())
blocs={}
for i,t in T: blocs.setdefault(i.split("-")[1][0],[]).extend(t)
def score(k):
    e=n=0; d={}
    for b,t in blocs.items():
        s=norm("".join(k.get(x.strip("?"),"") for x in t)); x=ed(s); e+=x;n+=len(s); d[b]=(round(1-x/max(1,len(s)),4),len(s))
    return 1-e/max(1,n),d
r,d=score(k); random.seed(20261222); W=[]
ks=list(k)
for _ in range(200):
    v=[k[a] for a in ks]; random.shuffle(v); W.append(score(dict(zip(ks,v)))[0])
W.sort(); ok=r>=.85 and r>=W[-1]+.30
print(json.dumps(dict(exactitude=round(r,4),blocs=d,temoin_max=round(W[-1],4),temoin_median=round(W[100],4),n_temoins=200,signes=sum(map(len,blocs.values())),reussite=bool(ok))))
