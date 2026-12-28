"""Search the Bari letters among the word initials of a corpus.
usage: bari_match.py [--n 6] file-or-zip ...      (plain text files, or a zip of .txt)
Seeds: exact runs of 6 initials. Each seed is stretched without gaps (match log(.9/p), miss log(.1/(1-p))); segments of one
text place whose diagonals differ by at most 12 are chained, so a lost or added word breaks nothing.
Reading orders: rows; rows alternately reversed; round the frame; side columns read down; and each of these backward.
Controls: shuffled plate (rows kept apart, same letters); 624 initials cut from the corpus itself with 5% and 15% wrong letters."""
import sys,zipfile,re,random,unicodedata,math,os
import numpy as np
sys.stdout.reconfigure(encoding='utf-8')
arg=sys.argv[1:]; K=6
if arg[0]=='--n': K=int(arg[1]); arg=arg[2:]
FS=arg[0]=='--fs'      # old prints: long s is often scanned as f, so F and S count as one letter
if FS: arg=arg[1:]
R={}
for l in open(sys.path[0]+'/bari.txt',encoding='utf-8'):
    k,*v=l.split(); R[k]=[x.replace('F','S') for x in v] if FS else v
S={k:''.join(v) for k,v in R.items()}
def orders(S,R4):
    top=[S['top1'],S['top2'],S['top3']]; bot=[S['bot1'],S['bot2'],S['bot3']]
    col=lambda q:[''.join(g[i] for g in q) for i in range(4)]
    L,Rr=R4['left'],R4['right']; pair=[a+b for a,b in zip(L,Rr)]
    o={'rows':top+[''.join(L),''.join(Rr)]+bot,
       'rows, sides line by line':top+[''.join(pair)]+bot,
       'alternate':[x if i%2==0 else x[::-1] for i,x in enumerate(top+pair+bot)],
       'round':top[:1]+[''.join(Rr)]+[bot[0][::-1]]+[''.join(L[::-1])]+[top[1]]+[bot[1][::-1]]+[top[2]]+[bot[2][::-1]],
       'columns down':top+col(L)+col(Rr)+bot}
    o={k:''.join(v) for k,v in o.items()}; o.update({k+', backward':v[::-1] for k,v in list(o.items())}); return o
W=[];src=[]
def add(name,t):
    t=re.sub(r'[-¬]\s*\n\s*','',t); t=unicodedata.normalize('NFD',t.lower()).replace('æ','ae').replace('œ','oe').replace('ſ','s')
    t=''.join(c for c in t if not unicodedata.combining(c))
    w=re.findall(r'[a-z]+',t.replace('j','i').replace('u','v').replace('k','c').replace('y','i')); W.extend(w); src.append((len(W),name))
for a in arg:
    if a.endswith('.zip'):
        z=zipfile.ZipFile(a)
        for f in z.namelist():
            if f.endswith('.txt'): add(f.split('/',1)[-1],z.read(f).decode('utf-8','replace'))
    else: add(os.path.basename(a)[:40],open(a,encoding='utf-8',errors='replace').read())
ends=np.array([e for e,_ in src])
where=lambda i: src[int(np.searchsorted(ends,i,side='right'))][1]
def code(a): 
    c=np.zeros(len(a)-K+1,dtype=np.int64)
    for i in range(K): c=c*26+a[i:len(a)-K+1+i]
    return c
def enc(s): return np.frombuffer(s.encode(),dtype=np.uint8).astype(np.int64)-65
def prep(idx):
    a=enc((lambda t:t.replace('F','S') if FS else t)(''.join(W[i][0] for i in idx).upper())); p=np.bincount(a,minlength=26)/len(a); p=np.maximum(p,1e-4)
    c=code(a); o=np.argsort(c,kind='stable'); return a,p,c[o],o
def search(q,db):
    a,p,cs,o=db; q=enc(q); M=np.log(.9/p); X=np.log(.1/(1-p)); n=len(q); N=len(a); done={}; seg=[]
    qc=code(q); lo=np.searchsorted(cs,qc); hi=np.searchsorted(cs,qc,side='right')
    for i in range(len(qc)):
        for h in o[lo[i]:hi[i]]:
            d=int(h)-i
            if done.get(d,-1)>=i: continue
            sc=float(M[q[i:i+K]].sum()); b=sc; r=i+K; e=r
            while r<n and r+d<N:
                sc+=M[q[r]] if a[r+d]==q[r] else X[q[r]]; r+=1
                if sc>b: b=sc;e=r
                elif sc<b-7: break
            sc=b; l=i-1; st=i
            while l>=0 and l+d>=0:
                sc+=M[q[l]] if a[l+d]==q[l] else X[q[l]]
                if sc>b: b=sc;st=l
                elif sc<b-7: break
                l-=1
            done[d]=e; seg.append((b,d,st,e))
    seg.sort(key=lambda x:x[1]); best=(0,None); j=0
    for i in range(len(seg)):          # chain: segments with near diagonals, taken in order without overlap
        g=[s for s in seg[i:i+40] if s[1]-seg[i][1]<=12]; g.sort(key=lambda x:x[2]); t=0;last=-9;u=[]
        for s in g:
            if s[2]>=last-3: t+=s[0]-(3 if u else 0); last=s[3]; u.append(s)
        if t>best[0]: best=(t,u)
    return (max((s[0] for s in seg),default=0),max(seg,default=None),best)
F={'et','in','ad','a','ab','de','ex','e','cvm','vt','per','ac','i','ii','iii','iv','v'}
random.seed(11)
for tag,idx in (('all words',range(len(W))),('without et, in, ad ...',[i for i,w in enumerate(W) if w not in F]),('without et',[i for i,w in enumerate(W) if w not in('et','e','ed')])):
    idx=list(idx); db=prep(idx); print('==',tag,len(idx),'words',flush=True)
    res=[]
    for k,q in orders(S,R).items():
        m,sg,ch=search(q,db); res.append((ch[0],m,k,sg,ch))
    res.sort(key=lambda x:-x[0]); print(' plate: best chain %.1f, best single run %.1f'%(res[0][0],max(r[1] for r in res)))
    for r in res[:3]:
        b,d,st,e=r[3]; q=orders(S,R)[r[2]]; print('   %-28s chain %.1f run %.1f %s | %s | %s'%(r[2],r[0],r[1],q[st:e],where(idx[st+d]),' '.join(W[idx[x]] for x in range(st+d,e+d))))
    sh=[]
    for _ in range(12):
        s2={k:''.join(random.sample(v,len(v))) for k,v in S.items()}; r2={k:[s2[k][i:i+4] for i in range(0,72,4)] for k in('left','right')}
        z=[search(q,db) for q in orders(s2,r2).values()]; sh.append((round(max(x[2][0] for x in z),1),round(max(x[0] for x in z),1)))
    print(' shuffled (chain, run):',sorted(sh,reverse=True))
    for err in (.05,.15):
        c=[]
        for _ in range(6):
            i=random.randrange(len(idx)-700); q=[chr(65+x) for x in db[0][i:i+624]]; q=[random.choice('ACDEIMPQSTV') if random.random()<err else x for x in q]
            # the source itself is in the corpus: must be found, also with one word in 40 dropped
            q=''.join(x for x in q if random.random()>.025); m,sg,ch=search(q,db); c.append((round(ch[0]),round(m)))
        print(' planted text, %d%% wrong, 2.5%% words lost (chain, run):'%(err*100),c)
