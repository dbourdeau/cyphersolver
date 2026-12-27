"""Usage: python3 -I -B measure.py key.tsv nl.json.gz transcription.txt
Transcription: one line per manuscript line, 'ID<TAB>tokens'. A token is a cipher group (30, a219, ? inside = unsure) ; clear words are in {braces}; '#' lines are ignored."""
import csv,gzip,json,math,random,re,sys,collections
key={r["group"]:r for r in csv.DictReader(open(sys.argv[1]),delimiter="\t")}
L={g:r["value"] for g,r in key.items() if r["kind"]=="letter"}
blocks=[];prev=None
for g in sorted(L,key=int):
    if prev and L[g]==L[prev] and int(g)==int(prev)+1: blocks[-1].append(g)
    else: blocks.append([g])
    prev=g
norm=lambda s:s.lower().replace("v","u").replace("j","i")
lex=json.load(gzip.open(sys.argv[2])); lex=lex.get("words",lex) if isinstance(lex,dict) else dict(lex)
tri=collections.Counter();bi=collections.Counter()
for w,n in lex.items():
    if not isinstance(n,(int,float)): continue
    w=norm(w)
    if not re.fullmatch("[a-z]+",w): continue
    s="^"+w+"^"
    for i in range(len(s)-2): tri[s[i:i+3]]+=n; bi[s[i:i+2]]+=n
runs=[];cur=[];groups=[]
for line in open(sys.argv[3]):
    if line.startswith("#") or not line.strip(): continue
    page,t=line.rstrip("\n").split("\t")
    for x in re.findall(r"\{[^}]*\}|[^\s.,{}]+",t):
        if x.startswith("{"): runs.append(cur);cur=[];continue
        groups.append((page,x))
        if x in L: cur.append(x)
        else: runs.append(cur);cur=[]
runs=[r for r in runs+[cur] if len(r)>=3]
def score(k):
    s=n=0
    for r in runs:
        t=norm("".join(k[g] for g in r))
        for i in range(len(t)-2): s+=math.log((tri[t[i:i+3]]+.5)/(bi[t[i:i+2]]+13.5));n+=1
    return s/n
tr=lambda a,b:math.floor(1000*a/b)/1000
kn=sum(g in key for _,g in groups)
print("cipher groups",len(groups),"distinct",len({g for _,g in groups}),"with a value in the frozen key",kn,tr(kn,len(groups)))
pr=collections.defaultdict(lambda:[0,0])
for p,g in groups: d=pr[p.split("-")[0]];d[0]+=g in key;d[1]+=1
for p,(a,b) in pr.items(): print(" ",p,a,"/",b,tr(a,b))
true=score(L);r=random.Random(1681);res=[]
for _ in range(200):
    v=[L[b[0]] for b in blocks]; r.shuffle(v); res.append(score({g:c for b,c in zip(blocks,v) for g in b}))
print("letter trigrams, per letter: frozen key %.3f; 200 shuffled keys mean %.3f best %.3f; shuffled >= frozen: %d"%(true,sum(res)/200,max(res),sum(x>=true for x in res)))
