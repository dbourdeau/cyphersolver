import csv,gzip,math,array,sys,re
W=sys.argv[1]; R=W+'/../../targets/'
def lm(files,A):
    c=None
    for f in files:
        a=array.array('I'); a.frombytes(gzip.decompress(open(f,'rb').read()))
        c=list(a) if c is None else [x+y for x,y in zip(c,a)]
    h=c[:A]; t=sum(h); st=A; p=[None,[(x+50/A)/(t+50) for x in h]]
    for n,w in ((2,50),(3,25),(4,12)):
        old=h; h=c[st:st+A**n]; st+=A**n; q=p[-1]; m=A**(n-1)
        p.append([(h[i]+w*q[i%m])/(old[i//A]+w) for i in range(A**n)])
    return p
def build(name,vals,freq,files,abc):
    A=len(abc); p=lm(files,A); L=[[math.log(x*A) for x in q] if q else None for q in p]
    ix={ch:i for i,ch in enumerate(abc)}
    V=[]
    for v in vals:
        v=v.lower().replace('ё','е').replace('й','и').replace('ъ','ь')
        V.append([ix[c] for c in v] if v and all(c in ix for c in v) else [])
    V.append([])
    fr=[freq.get(i,0)+1.0 for i in range(100)]; T=sum(fr); pr=[x/T for x in fr]
    d=[(sum(pr[10*i:10*i+10])+sum(pr[i::10]))/2 for i in range(10)]
    known=[bool(V[i]) or vals[i] in '."' and vals[i]!='' for i in range(100)]
    base=[max(-3,min(2.0,math.log(pr[i]/(d[i//10]*d[i%10])))) if known[i] else -2.5 for i in range(100)]
    out=array.array('f',bytes(4*101**3)); memo={}
    for a in range(101):
        for b in range(101):
            ctx=tuple((V[a]+V[b] if V[b] else [])[-3:]); k=memo.get(ctx)
            if k is None:
                k=[]
                for s in range(100):
                    c=list(ctx); g=0
                    for ch in V[s]:
                        c.append(ch); c=c[-4:]; j=0
                        for x in c: j=j*A+x
                        g+=L[len(c)][j]
                    k.append(max(-4,min(3.5,g))+base[s] if known[s] else -2.5)
                k.append(-2.5 if False else 0.0-1.0); memo[ctx]=k
            o=(a*101+b)*101
            for s in range(101): out[o+s]=k[s]
    out.tofile(open(W+'/'+name+'.f32','wb')); print(name,len(memo))
S=R+'swet1921/'; k=list(csv.DictReader(open(S+'key.tsv'),delimiter='\t',quoting=3))
build('ru',[r['text'] for r in k],{int(r['pair']):int(r['train_N'] or 0) for r in k},[S+'dvp.u32.gz'],"абвгдежзиклмнопрстуфхцчшщыьэюя")
S=R+'swet1921_latin/'; k=list(csv.DictReader(open(S+'key.tsv'),delimiter='\t',quoting=3)); f={}
for r in csv.DictReader(open(S+'development.tsv'),delimiter='\t'):
    for x in r['pairs'].split():
        if x.isdigit(): f[int(x)]=f.get(int(x),0)+1
build('la',[r['value'] for r in k],f,[S+'de.u32.gz',S+'fr.u32.gz'],"abcdefghijklmnopqrstuvwxyz")
