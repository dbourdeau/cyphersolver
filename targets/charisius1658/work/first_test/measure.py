import re,gzip,json,math,random,collections,sys,glob,os
C=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__))
def fold(s):
    s=s.lower()
    for a,b in (('å','aa'),('æ','e'),('œ','e'),('ø','o'),('ö','o'),('ä','e'),('ü','u'),('ÿ','y'),('ß','ss'),('j','i'),('v','u'),('w','u')): s=s.replace(a,b)
    return re.sub('[^a-z]','',s)
txt=''.join(fold(open(f'{C}/targets/{f}').read()) for f in ('sehested1657/reading.md','vibejuel1649/reading.md','vibejuel1649/decryption.txt','juel1647/reading_chancellor.md','juel1647/reading_king.md'))
lx=json.load(gzip.open(f'{C}/lang/lexicons/da.json.gz')); w=lx.get('words',lx) if isinstance(lx,dict) else lx
c3=collections.Counter();c2=collections.Counter()
def add(s,k):
    for i in range(len(s)-2): c3[s[i:i+3]]+=k; c2[s[i:i+2]]+=k
add(txt,1)
for x in list(w): add(fold(str(x)),.05)
A='abcdefghijklmnopqrstuvwxyz'
LP={a+b+c:math.log((c3[a+b+c]+.1)/(c2[a+b]+2.6)) for a in A for b in A for c in A}
def num(x): return int(re.split(r'[?/|]',x)[0])
T={}
for f in sorted(glob.glob(H+'/sheets/T*.tsv')):
    r=[l.rstrip('\n').split('\t') for l in open(f) if l.strip()]
    L=[(fold(x.strip('?')) or '~')[0] for x in r[0][4:]]
    T[os.path.basename(f)[:3]]=(L,{num(v):i for i,q in enumerate(r[1:]) for v in q[1:4]},[{num(v):j for j,v in reversed(list(enumerate(q[4:])))} for q in r[1:]])
k=[l.split() for l in open(H+'/sheets/K3_letters.tsv')]; k=[(int(a),b) for a,b in k]
v=[(a,b) for a,b in k if b!='-']
K3null={a for a,b in k if b=='-'}
T['K3']=([b for a,b in v],{a:0 for a in K3null},[{a:j for j,(a,b) in enumerate(v)}])
runs=[]
s=' '.join(re.sub(r'^\S+\s+','',l.strip()) for l in open(H+'/letter_r1.txt') if l.strip())
cur=[]
for t in re.findall(r'\{[^}]*\}|\d+(?:\|\d+)*',s):
    n=None if t[0]=='{' else num(t)
    if n is None or n>=100:
        if cur: runs.append(cur); cur=[]
    else: cur.append(n)
if cur: runs.append(cur)
def path(t,runs):
    L,idx,rows=t; r=0; out=[]
    for q in runs:
        o=[]
        for n in q:
            if n in idx: r=idx[n]
            else: o.append((r,rows[r].get(n)))
        out.append(o)
    return out
def score(p,perm):
    s=n=0
    for o in p:
        x=[None if j is None else perm[r][j] for r,j in o]
        for i in range(len(x)-2):
            a,b,c=x[i:i+3]; n+=1
            s+=-6 if None in(a,b,c) or '~' in(a,b,c) else LP[a+b+c]
    return s/n if n else -6
def best(P,shuf,rng=None):
    m=(-9,'')
    for k,(L,i,rows) in T.items():
        perm=[rng.sample(L,len(L)) if shuf else L for _ in rows]
        m=max(m,(score(P[k],perm),k))
    return m
if __name__=='__main__':
    print('runs',len(runs),'numbers',sum(map(len,runs)),'corpus',len(txt))
    P={k:path(t,runs) for k,t in T.items()}
    for k,t in T.items():
        x=[j for o in P[k] for j in o]; ms=sum(j[1] is None for j in x)
        print(k,'score %.3f'%score(P[k],[t[0]]*len(t[2])),'misses %d/%d'%(ms,len(x)))
    tr=best(P,False); rng=random.Random(260610); N=5000
    c=[best(P,True,rng)[0] for _ in range(N)]
    print('TRUE MAX',tr,'| control max: mean %.3f best %.3f; >= true: %d of %d'%(sum(c)/N,max(c),sum(x>=tr[0] for x in c),N))
    top=max(c)
    print('decode of',tr[1],' / '.join(''.join('.' if j is None else T[tr[1]][0][j] for r,j in o) for o in P[tr[1]]))
    # power check: Danish passage enciphered with each table
    src=re.sub('[^a-z]','',txt[20000:24000]); 
    for k,(L,idx,rows) in T.items():
        inv=[{L[j]:n for n,j in q.items()} for q in rows]; ix=[[n for n,i in idx.items() if i==r] for r in range(len(rows))]
        g=random.Random(1); i=0; rr=[]
        for q in runs:
            r=g.randrange(len(rows)); o=[g.choice(ix[r])] if ix[r] else []
            while len(o)<len(q):
                if src[i] in inv[r]: o.append(inv[r][src[i]])
                i+=1
            rr.append(o)
        x=score(path(T[k],rr),[L]*len(rows)); print('power',k,'%.3f'%x,'passes' if x>top else 'FAILS')
