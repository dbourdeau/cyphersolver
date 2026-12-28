"""The seven-group run of DLI.3.411.1 against 200 keys with the syllable values permuted (protocol A)."""
import random,math,re,collections,pathlib
ROOT=next(p for p in pathlib.Path(__file__).resolve().parents if (p/"targets"/"diaz1886").is_dir())
def show(p): return (ROOT/p).read_text(encoding="utf-8")
K85=dict(l.split("\t")[:2] for l in show("targets/reyes1885/key_1885.tsv").splitlines()[1:] if "\t" in l)
K86={l.split("\t")[0]:l.split("\t")[1] for l in show("targets/diaz1886/KEY_FROZEN.tsv").splitlines() if l[:1].isdigit()}
# 1885 syllable = 1886 - 50 (law published in reyes1885/NOTES)
syl={int(c)-50:v for c,v in K86.items() if c.isdigit() and 150<=int(c)<450}
for c,v in K85.items():
    if re.fullmatch(r"[1-3]\d\d",c): syl[int(c)]=v
runs=[[102,284,322,227,310,244,318],[145,243],[266]]
for r in runs: print(r,[(c,syl.get(c),"1885" if str(c) in K85 else "1886 shift") for c in r])
print("162 instead of 102:",syl.get(162))
files=sorted(p.relative_to(ROOT).as_posix() for p in (ROOT/"targets/diaz1886").rglob("*.es.txt"))
t=re.sub("[^a-zñ]"," "," ".join(show(f) for f in files).lower().translate(str.maketrans("áéíóúü","aeiouu")));print("model letters",len(t),"files",len(files))
bi=collections.Counter(zip(t,t[1:]));un=collections.Counter(t)
def sc(s): s=" "+s+" "; return sum(math.log((bi[(a,b)]+.5)/(un[a]+14)) for a,b in zip(s,s[1:]))/(len(s)-1)
real="".join(syl[c] for c in runs[0]);b=sc(real);print(real,round(b,3))
random.seed(1);cs=sorted(syl);n=0;best=[]
for i in range(200):
    v=[syl[c] for c in cs];random.shuffle(v);d=dict(zip(cs,v));s="".join(d[c] for c in runs[0]);best.append((round(sc(s),3),s))
best.sort(reverse=True);print("witnesses >= real:",sum(x[0]>=b for x in best),"of 200; best",best[:6])
