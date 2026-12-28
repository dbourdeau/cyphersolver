import sys,re,random,math,collections
def key(f):
    k={}
    for l in open(f,encoding="utf8").read().split("\n")[1:]:
        if l.strip(): p=l.split("\t"); k[p[0]]=p[2].strip()
    k.pop("hmom",None); return k
def toks(f,k):
    o=[]
    for l in open(f,encoding="utf8"):
        if not re.match(r"\s*L\d+",l): continue
        l=re.sub(r"^\s*L\d+[:.]?\s*","",l); l=re.sub(r"\?\([^)]*\)","?",re.sub("/[^/]*/"," ",l)); o+=[t for t in l.split() if t in k]
    return o
k=key(sys.argv[1]); A="abcdefghilmnopqrstux"
tr="".join(k[t] for f in sys.argv[3:] for t in toks(f,k) if len(k[t])<=3); tr=[c for c in tr if c in A]
bi=collections.Counter(zip(tr,tr[1:])); un=collections.Counter(tr[:-1])
def sc(k,T):
    s=[c for t in T if len(k[t])<=3 for c in k[t] if c in A]
    return sum(math.log((bi[a,b]+.5)/(un[a]+.5*len(A))) for a,b in zip(s,s[1:]))/(len(s)-1),len(s)
T=toks(sys.argv[2],k); true,n=sc(k,T); L=[x for x in k if len(k[x])==1]; r=random.Random(1513); C=[]
for i in range(200):
    v=[k[x] for x in L]; r.shuffle(v); q=dict(k); q.update(zip(L,v)); C.append(sc(q,T)[0])
m=sum(C)/200; sd=(sum((x-m)**2 for x in C)/200)**.5
print("train letters",len(tr),"target letters",n,"true %.3f best control %.3f mean %.3f z %.1f"%(true,max(C),m,(true-m)/sd),"PASS" if true>max(C) and (true-m)/sd>=5 else "FAIL")

