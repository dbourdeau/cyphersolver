"""Word-level annealer: Viterbi segmentation of the decrypt under a period-Italian word unigram model (OOV words by a letter
trigram with a penalty), plus the sign-choice term of solve4. python solve5.py TOK restarts iters fix= syl= seed= top= start="""
import sys,re,os,glob,collections,math
import numpy as np, numba as nb
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(H,'..','..'); sys.path.insert(0,ROOT)
a=[x for x in sys.argv[1:] if '=' not in x]; o=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x)
AL='abcdefghilmnopqrstuz'; IX={c:i for i,c in enumerate(AL)}; A=20
def norm(t):
    import unicodedata
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    t=re.sub("[^a-z]",' ',t); return t.replace('v','u').replace('j','i').replace('y','i').replace('k','c').replace('w','u').replace('x','s')
cache=os.path.join(os.path.dirname(a[0]),'words.txt')
if not os.path.exists(cache):
    C=collections.Counter()
    for f in sorted(glob.glob(os.path.join(ROOT,'lang','corpora','it-*.txt'))): C.update(norm(open(f,encoding='utf-8',errors='ignore').read()).split())
    open(cache,'w').write('\n'.join('%s %d'%(w,c) for w,c in C.most_common() if c>=3 or len(w)>25))
W=[(l.split()[0],int(l.split()[1])) for l in open(cache)]
ONE={'a','e','o','i','l','d','n','c','s'}
W=[(w,c) for w,c in W if (len(w)>1 or w in ONE) and len(w)<=16 and all(x in IX for x in w)]
# two-letter noise from the prints: keep only the commoner ones
W=[(w,c) for w,c in W if c>=(3000 if len(w)==2 else 150 if len(w)==3 else 40 if len(w)==4 else 12)]
T=sum(c for _,c in W)
ch=[[-1]*A]; val=[0.0]
for w,c in W:
    n=0
    for x in w:
        i=IX[x]
        if ch[n][i]<0: ch[n][i]=len(ch); ch.append([-1]*A); val.append(0.0)
        n=ch[n][i]
    val[n]=math.log(c/T)
TR=np.array(ch,np.int32); VV=np.array(val)
# trigram for OOV
c3=np.full((A,A,A),0.1)
for w,c in W:
    x=[IX[z] for z in w]
    for i in range(2,len(x)): c3[x[i-2],x[i-1],x[i]]+=c
L3=np.log(c3/c3.sum(2,keepdims=True))
VAL=list(AL)+['_','bb','cc','dd','ff','gg','ll','mm','nn','pp','rr','ss','tt','zz']
if o.get('syl','1')=='1': VAL+=['in','che','chi','per','con','non','di','la','lo','le','li','el','il','de','et','gn','gl','ch','gh','qu','st','re','ra','ri','ta','te','to','ti','na','no','ne','ni','da','ma','me','mi','se','sa','si','so','ca','co','ci','an','en','on','un','al','ar','er','or','questo','quello','uostra','signoria','duca','fiorentini','signori','tione']
VAL=list(dict.fromkeys(VAL)); VI={v:i for i,v in enumerate(VAL)}; NV=len(VAL); NUL=VI['_']
VT=np.full((NV,10),-1)
for i,v in enumerate(VAL):
    if v!='_':
        for j,x in enumerate(v): VT[i,j]=IX[x]
runs=[]
for l in open(a[0],encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    for p in re.split(r'\[[^\]]*\]',l):
        t=[x for x in p.split() if x!='.']
        if t: runs.append(t)
signs=sorted({s for r in runs for s in r}); si={s:i for i,s in enumerate(signs)}; S=len(signs)
seq=[]
for r in runs: seq+=[si[s] for s in r]+[-1]
seq=np.array(seq); cnt=np.array([(seq==i).sum() for i in range(S)],float); N=cnt.sum(); base=(cnt*np.log(cnt/N)).sum()
allowed=np.zeros((S,NV),np.bool_); allowed[:]=True
for kv in o.get('fix','').split(','):
    if ':' in kv:
        g,c=kv.rsplit(':',1)
        if g in si: allowed[si[g]]=False; allowed[si[g],[VI[z] for z in c.split('/')]]=True
vp=float(o.get('vp',3)); prior=np.array([0. if len(v)==1 else (0.7 if v[0]==v[-1] and len(v)==2 else vp) for v in VAL]); prior[NUL]=0.5
NP=float(o.get('nullp',-2.5)); OOV=float(o.get('oov',-9)); OL=float(o.get('ol',-0.8))
@nb.njit
def lmrun(b,n,TR,VV,L3,OOV,OL,dp,bk):
    dp[0]=0.
    for i in range(1,n+1): dp[i]=-1e9
    for i in range(n):
        d=dp[i]; nd=0; ok=True; oov=d+OOV
        for j in range(i,min(n,i+16)):
            if ok:
                nd=TR[nd,b[j]]
                if nd<0: ok=False
                else:
                    if VV[nd]<0 and d+VV[nd]>dp[j+1]: dp[j+1]=d+VV[nd]; bk[j+1]=i
            oov+= (L3[b[j-2],b[j-1],b[j]] if j-i>=2 else -2.6)+OL
            if oov>dp[j+1]: dp[j+1]=oov; bk[j+1]=-i-1
            if j+1==n and ok and j>i:  # word cut by the end of the run
                x=d-7.5
                if x>dp[n]: dp[n]=x; bk[n]=i
    return dp[n]
@nb.njit
def score(key,seq,VT,NV,NUL,cnt,prior,NP,TR,VV,L3,OOV,OL,buf,dp,bk):
    s=0.0; n=0
    for x in seq:
        if x<0: s+=lmrun(buf,n,TR,VV,L3,OOV,OL,dp,bk); n=0; continue
        v=key[x]
        if v==NUL: s+=NP; continue
        for j in range(10):
            if VT[v,j]<0: break
            buf[n]=VT[v,j]; n+=1
    ob=np.zeros(NV)
    for i in range(len(key)): ob[key[i]]+=cnt[i]
    for i in range(len(key)): s+=cnt[i]*np.log(cnt[i]/ob[key[i]])-prior[key[i]]
    return s
@nb.njit(parallel=True)
def many(R,seed,IT,seq,VT,NV,NUL,cnt,prior,NP,TR,VV,L3,OOV,OL,allowed,T0,T1,A1):
    S=len(cnt); sc=np.zeros(R); ks=np.zeros((R,S),np.int64)
    for r in nb.prange(R):
        np.random.seed(seed*1000+r); buf=np.zeros(4000,np.int64); dp=np.zeros(4001); bk=np.zeros(4001,np.int64)
        key=np.zeros(S,np.int64)
        for i in range(S):
            while True:
                v=np.random.randint(20) if allowed[i,:20].any() else np.random.randint(NV)
                if allowed[i,v]: break
            key[i]=v
        cur=score(key,seq,VT,NV,NUL,cnt,prior,NP,TR,VV,L3,OOV,OL,buf,dp,bk); best=cur; bkk=key.copy()
        for it in range(IT):
            T=T0*(T1/T0)**(it/IT); i=np.random.randint(S); oi=key[i]; j=-1; oj=0
            if np.random.random()<0.75:
                v=np.random.randint(21) if np.random.random()<0.6 else np.random.randint(NV)
                if v==oi or not allowed[i,v]: continue
                key[i]=v
            else:
                j=np.random.randint(S); oj=key[j]
                if oj==oi or not allowed[i,oj] or not allowed[j,oi]: continue
                key[i]=oj; key[j]=oi
            s=score(key,seq,VT,NV,NUL,cnt,prior,NP,TR,VV,L3,OOV,OL,buf,dp,bk)
            if s>=cur or np.random.random()<np.exp((s-cur)/T):
                cur=s
                if s>best: best=s; bkk=key.copy()
            else:
                if j>=0: key[j]=oj
                key[i]=oi
        sc[r]=best; ks[r]=bkk
    return sc,ks
def show(k):
    out=[]
    for r in runs:
        b=''.join(VAL[k[si[x]]] for x in r).replace('_',''); n=len(b)
        if not n: out.append('-'); continue
        dp=np.zeros(n+1); bk=np.zeros(n+1,np.int64); lmrun(np.array([IX[c] for c in b]),n,TR,VV,L3,OOV,OL,dp,bk)
        i=n; w=[]
        while i>0:
            j=bk[i]
            if j<0: w.append(b[-j-1:i].upper()); i=-j-1
            else: w.append(b[j:i]); i=j
        out.append(' '.join(w[::-1]))
    return ' | '.join(out)
R=int(a[1]); IT=int(a[2])
sc,ks=many(R,int(o.get('seed',1)),IT,seq,VT,NV,NUL,cnt,prior,NP,TR,VV,L3,OOV,OL,allowed,float(o.get('t0',8)),float(o.get('t1',0.7)),20)
od=np.argsort(-sc)
print('score-unigram %.1f; next %s'%(sc[od[0]]-base,[round(x-base,1) for x in sc[od[1:6]]]))
for z in od[:int(o.get('top',1))]: print(show(ks[z]))
if o.get('cons'): print(' '.join('%s(%d)=%s'%(signs[i],cnt[i],','.join('%s%d'%(VAL[v],c) for v,c in collections.Counter(ks[od[:8],i]).most_common(3))) for i in np.argsort(-cnt)))
