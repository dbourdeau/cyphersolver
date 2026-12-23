# Regles fixees avant decodage : 4 chiffres colles = 2+2 dans A et B ; {clair,qty,signe,sym,marge,marg,trait,date,fol,sup} = ni nombre ni coupure sauf clair/qty (mot clair)
import re,json,difflib,random,unicodedata,collections,math
R='/Users/bdudout/Documents/cypher/dechiffrements-europe/'
K=json.load(open('cle-111-112.json'))['lettres']
def rd(f):
    o={}
    for l in open(f):
        m=re.match(r'\s*v0?(89|90)\s+(L\w*)\s*(.*)',l)
        if not m: continue
        s=re.sub(r'\{(clair|qty)[^{}]*\}',' mot ',m[3]);s=re.sub(r'\{(?!ray)[^{}]*\}',' ',s)
        s=re.sub(r'(?<!\d)(\d\d)(\d\d)(?!\d)(\??)',r'\1\3 \2\3',s);ray=False
        for x in re.findall(r'\{ray[eé]e?\s*:|\{|\}|\d+\??|\?|[^\W\d_]+\??|\[[^\]]*\]',s):
            if x.startswith('{ray'): ray=True
            elif x=='}': ray=False
            elif x=='{': pass
            elif re.match(r'\d|\?',x): o.setdefault(m[1],[]).append(dict(t=x,n=x.rstrip('?'),ray=ray,l=m[2]))
            else: o.setdefault(m[1],[]).append(dict(w=x,ray=ray,l=m[2]))
    return o
A,B=rd('transcription-A.txt'),rd('transcription-B.txt');out=[];sid=0
for pg in ('89','90'):
    a=[x for x in A.get(pg,[]) if 't' in x];full=B.get(pg,[]);idx=[i for i,x in enumerate(full) if 't' in x];b=[full[i] for i in idx]
    n,m=len(a),len(b);c=lambda i,j:0 if a[i-1]['n']==b[j-1]['n'] else 1.5-difflib.SequenceMatcher(None,a[i-1]['n'],b[j-1]['n']).ratio()/2
    D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1): D[i][j]=i+j if not i or not j else min(D[i-1][j-1]+c(i,j),D[i-1][j]+1,D[i][j-1]+1)
    i,j=n,m;col=[]
    while i or j:
        if i and j and abs(D[i][j]-D[i-1][j-1]-c(i,j))<1e-9: i-=1;j-=1;col.append((i,j))
        elif i and abs(D[i][j]-D[i-1][j]-1)<1e-9: i-=1;col.append((i,None))
        else: j-=1;col.append((None,j))
    last=-1;cur=None
    for i,j in col[::-1]:
        if j is not None:
            k=idx[j]
            if cur is None or any('w' in x and not x['ray'] for x in full[last+1:k]): sid+=1;cur=sid
            last=k
        elif cur is None: sid+=1;cur=sid
        x=a[i] if i is not None else None;y=b[j] if j is not None else None
        if all(q is None or q['ray'] for q in (x,y)): continue
        eq=bool(x and y and x['n'] and x['n']==y['n'] and not('?' in x['t'] and '?' in y['t']))
        nm=(y and y['n']) or (x and x['n']) or '?'
        out.append(dict(vue=pg,serie=sid,ligne=(y or x)['l'],A=x and x['t'],B=y and y['t'],num=nm,accord=eq,lettre=not nm.isdigit() or int(nm)<=30))
json.dump(out,open('positions-H.json','x'),indent=0)
AL='abcdefghiklmnopqrstuwxyz'
def norm(t):
    i=t.find('*** START');t=t[i:t.find('*** END')] if i>=0 else t
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('j','i').replace('v','u').replace('ß','ss')
    return re.sub('[^'+AL+']+','',t)
C=R+'cistarelli-1520/sources/corpus/pg'
corp={'de':['corpus-de-pg55171.txt'],'la':[R+'moronus-1511/cribs-2026-11-05/tools/latin_corpus.txt'],'fr':[R+'cambrai-luxembourg-1710/test-villars1710/corpus_fr_1700_rakoczi.txt'],'it':[C+x+'.txt' for x in('56498','61704','61705','61706','45334')]}
class LM:
    def __init__(s,t):
        s.c=[collections.Counter(t[i:i+n] for i in range(len(t)-n+1)) for n in range(1,5)];s.N=len(t);s.m={}
    def p(s,h,x):
        if (h,x) in s.m: return s.m[h,x]
        q=(s.c[0][x]+1)/(s.N+len(AL))
        for n in range(1,len(h)+1): g=h[-n:];q=(s.c[n][g+x]+5*q)/(s.c[n-1][g]+5)
        s.m[h,x]=math.log10(q);return s.m[h,x]
    def sc(s,w):
        t=0;h='';k=0
        for x in w:
            if x is None: h='';continue
            t+=s.p(h,x);k+=1;h=(h+x)[-3:]
        return t,k
L={k:LM(norm(' '.join(open(f,errors='replace').read() for f in v))) for k,v in corp.items()}
S=collections.OrderedDict()
for p in out: S.setdefault(p['serie'],[]).append(p['num'] if p['accord'] and p['num'] in K else None)
S=list(S.values());ks=sorted({x for s in S for x in s if x},key=int);v=[K[x] for x in ks]
def f(k,la):
    t=n=0
    for s in S: a,b=L[la].sc([k.get(q) for q in s]);t+=a;n+=b
    return t/n
r=random.Random(20261222);W={l:[] for l in L};real={l:f(K,l) for l in L}
for _ in range(5000):
    r.shuffle(v);k=dict(zip(ks,v))
    for l in L: W[l].append(f(k,l))
res=dict(positions=len(out),accord=sum(p['accord'] for p in out),decodees=sum(x is not None for s in S for x in s),accord_hors_cle=dict(collections.Counter(p['num'] for p in out if p['accord'] and p['num'] not in K)));Z={}
for l in L:
    m=sum(W[l])/5000;sd=(sum((x-m)**2 for x in W[l])/5000)**.5;Z[l]=[(x-m)/sd for x in W[l]]
    res[l]=dict(reel=real[l],moyenne=m,max=max(W[l]),z=(real[l]-m)/sd,ge=sum(x>=real[l] for x in W[l]))
M=max(res['de']['z'],res['la']['z']);g=sum(max(x,y)>=M for x,y in zip(Z['de'],Z['la']))
res['decisif']=dict(stat=M,temoins_ge=g,REUSSI=g==0 and M>=4 and res['decodees']>=60)
json.dump(res,open('resultat-langue.json','x'),indent=1);print(json.dumps(res))
s={}
for p in out: s.setdefault((p['vue'],p['serie']),[]).append(p)
open('sortie-decodee.txt','x').write('\n'.join(f"v{a} S{b} "+' '.join(p['num']+'='+K.get(p['num'],'·')+('' if p['accord'] else '!') for p in q) for (a,b),q in s.items())+'\n')
