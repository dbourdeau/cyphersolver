"""Mesure unique M01 : python3 measure_m01.py K0.tsv H-chiffre.txt H-glose.txt"""
import sys,random,json,re,unicodedata
def norm(s):
    s=unicodedata.normalize("NFD",s.lower()); s="".join(c for c in s if not unicodedata.combining(c))
    s=s.replace("v","u").replace("j","i").replace("y","i"); return re.sub(r"[^a-z?]","",s)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        c=[i]
        for j,cb in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(ca!=cb)))
        p=c
    return p[-1]
K={}; alpha=[]
for l in open(sys.argv[1]):
    if l.startswith("#") or "\t" not in l: continue
    k,v=l.rstrip("\n").split("\t")[:2]
    if len(v)==1 and v.isalpha() and k not in K: K[k]=v; alpha.append(k)
C={};G={}
for l in open(sys.argv[2]):
    if l.startswith("#") or "\t" not in l: continue
    s,t=l.rstrip("\n").split("\t"); C[s]=t.split()
for l in open(sys.argv[3]):
    if l.startswith("#") or "\t" not in l: continue
    s,t=l.rstrip("\n").split("\t"); G[s]=norm(t)
segs=[s for s in C if s in G]
toks=[t for s in segs for t in C[s]]
cov=sum(t in K for t in toks)/len(toks)
def score(KK):
    d=sum(lev("".join(KK.get(t,"?") for t in C[s]),G[s]) for s in segs); n=sum(len(G[s]) for s in segs)
    return 1-d/n
car=score(K); rng=random.Random(1566); vals=[K[k] for k in alpha]; T=[]
for _ in range(200):
    v=vals[:]; rng.shuffle(v); T.append(score(dict(zip(alpha,v))))
best=max(T)
print(json.dumps({"segments":segs,"n_jetons":len(toks),"couverture_K0":round(cov,4),
 "accord_car":round(car,4),"temoin_max":round(best,4),"temoin_moy":round(sum(T)/len(T),4),
 "critere":"couverture>=0.85 ; car>=0.85 ET car>=temoin_max+0.30",
 "valide":bool(cov>=0.85 and car>=0.85 and car>=best+0.30),
 "decode":{s:"".join(K.get(t,"?") for t in C[s]) for s in segs},"glose":{s:G[s] for s in segs}},ensure_ascii=False,indent=1))
