import csv,re,pickle,math,random
lex=pickle.load(open('lex.pkl','rb')); TOT=sum(lex.values())
wl={w:math.log(c/TOT) for w,c in lex.items() if c>=3 and len(w)<=16}
def seg(s):
    n=len(s);b=[0.]+[-1e9]*n;p=[0]*(n+1)
    for i in range(1,n+1):
        for j in range(max(0,i-16),i):
            t=b[j]+wl.get(s[j:i],-9-2.5*(i-j))
            if t>b[i]:b[i]=t;p[i]=j
    o=[];i=n
    while i:o.append(s[p[i]:i]);i=p[i]
    return o[::-1]
def runs(f,lo,hi):
    r=[]
    for ln in open(f,encoding='utf8'):
        n=int(ln.split('.')[0])
        if lo<=n<=hi: r+=[(n,re.sub(r'\s','',t)) for t in re.split(r'\[[^\]]*\]',ln[ln.index('.')+1:]) if t.strip()]
    return r
def key(f): return {r['sign']:r['letter'] for r in csv.DictReader(open(f,encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
def cov(R,K):
    k=t=0
    for n,s in R:
        d=''.join(K.get(c,'').replace('·','').replace('?','') for c in s)
        for w in seg(d):
            t+=len(w)
            if w in wl and len(w)>=3 and lex[w]>=20:k+=len(w)
    return k,t,round(100*k/max(t,1))
k4,k5=key('key4.tsv'),key('key5.tsv')
for nm,lo,hi in (('c62r',2,21),('c49r+c60r',22,28)):
    print(nm,'v4 key/v4 text',cov(runs('trans5.txt',lo,hi),k4),'| v5 key/v5 text',cov(runs('trans6.txt',lo,hi),k5))
    R=runs('trans6.txt',lo,hi);v=list(k5.values());z=[]
    for s in range(200):
        random.Random(s).shuffle(v);z.append(cov(R,dict(zip(k5,v)))[2])
        v=list(k5.values())
    print('  200 shuffled keys: mean',sum(z)/200,'max',max(z))
