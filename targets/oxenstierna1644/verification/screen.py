import re,glob,gzip,json,random,csv
B='./'
L='./lang/lexicons/'
r1=[23,29,11,12,35,1152,47,84,53,169]
r2=[33,14,85,77,81,38,38,24,17,32,56,59,203,3540,19,18,20,42,57,44,37,60,27,61,20,66,80,32,44,16,68,27,33,14,37,41,38,18,32]
import unicodedata
nz=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode().replace('j','i').replace('v','u').replace('w','u'))
lex={}
for g in ('sv','la','de','fr'):
    try: d=json.load(gzip.open(L+g+'.json.gz'))
    except Exception as e: print(g,e); continue
    w=d if isinstance(d,list) else next((v for v in d.values() if isinstance(v,(list,dict)) and len(v)>1000),d)
    w=list(w)[:30000]
    lex[g]={nz(x if isinstance(x,str) else x[0]) for x in w}; lex[g]={x for x in lex[g] if len(x)>=3}
print({k:len(v) for k,v in lex.items()})
def cover(s,W):
    b=[0]*(len(s)+1)
    for i in range(1,len(s)+1):
        b[i]=b[i-1]
        for n in range(3,min(14,i)+1):
            if s[i-n:i] in W: b[i]=max(b[i],b[i-n]+n*(1 if n>3 else .7))
    return b[-1]
def dec(k,sh): return [''.join(k.get(x+sh,'_') for x in r) for r in (r1,r2)]
def score(k,sh):
    a=dec(k,sh); n=sum(x+sh in k for x in r1+r2)/len(r1+r2); s=[re.sub('_','',x) for x in a]; m=sum(map(len,s)) or 1
    return max(sum(cover(x,W) for x in s)/m for W in lex.values())*n,n,a
keys={}
for p in glob.glob(B+'targets/**/*key*.tsv',recursive=True)+[B+'ox35_key_oxenstierna1635.tsv']:
    k={}
    try:
        for l in open(p,errors='replace'):
            c=l.rstrip('\n').split('\t')
            if len(c)>1 and re.fullmatch(r'\d{1,4}',c[0]):
                v=nz(c[1]);
                if v: k.setdefault(int(c[0]),v)
    except Exception: continue
    if sum(1 for x in k if x<100 and len(k[x])<=2)>=18: keys[p.replace(B,'')]=k
print('keys',len(keys)); R=random.Random(3); hits=[]; nt=0
for p,k in keys.items():
    for sh in range(-60,61):
        if sum(x+sh in k for x in r1+r2)<.8*49: continue
        nt+=1; s,n,a=score(k,sh)
        ks=list(k); vs=[k[x] for x in ks]; ok=True;mx=0
        for _ in range(200):
            R.shuffle(vs); t=score(dict(zip(ks,vs)),sh)[0]; mx=max(mx,t)
            if t>=s: ok=False;break
        if ok: hits.append((s-mx,s,n,p,sh,a))
print('tests',nt,'hits',len(hits))
for h in sorted(hits,reverse=True)[:25]: print(h)
