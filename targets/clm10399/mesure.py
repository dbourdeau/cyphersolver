import json,gzip,random,sys,collections
W,LEX=sys.argv[1:3]
lex=json.loads(gzip.open(LEX).read())
runs=[]
for l in open(W+"/transcription-clm10399-v23.tsv"):
    if l[0]=="#":continue
    r,p,g,gl,al=l.rstrip("\n").split("\t"); g=g.split(); assert len(g)==len(al),(r,len(g),len(al))
    runs.append((r,[None if x[0]=="?" else int(x.rstrip("?")) for x in g],["?" in x for x in g],al,gl))
def learn(rs,mod):
    c=collections.defaultdict(collections.Counter)
    for r,g,d,al,_ in rs:
        for n,dd,a in zip(g,d,al):
            if n is None or dd or a==".":continue
            c[n%mod if mod else n][a]+=1
    # tie: first seen
    return {k:v.most_common(1)[0][0] for k,v in c.items()}
def score(tabs,mod):
    ok=tot=cov=0
    for (r,g,d,al,_),t in zip(runs,tabs):
        for n,a in zip(g,al):
            if a==".":continue
            tot+=1
            if n is None:continue
            v=t.get(n%mod if mod else n)
            cov+=v is not None; ok+=v==a
    return ok,cov,tot
out={}
for name,mod in(("primary_direct",0),("secondary_mod24",24)):
    tabs=[learn([x for x in runs if x is not h],mod) for h in runs]
    ok,cov,tot=score(tabs,mod)
    rnd=random.Random(20261228); w=[]
    for _ in range(200):
        pt=[]
        for t in tabs:
            k=list(t);v=[t[i] for i in k];rnd.shuffle(v);pt.append(dict(zip(k,v)))
        w.append(score(pt,mod)[0]/tot)
    words=[]
    for h,t in zip(runs,tabs):
        s="".join("_" if n is None else t.get(n%mod if mod else n,"_") for n in h[1])
        words.append([h[0],h[4],s,s in lex])
    out[name]=dict(ok=ok,covered=cov,total=tot,rate=round(ok/tot,3),witness_max=round(max(w),3),witness_mean=round(sum(w)/200,3),passed=ok/tot>=.85 and ok/tot>=max(w)+.30,words=words)
print(json.dumps(out,indent=1))
