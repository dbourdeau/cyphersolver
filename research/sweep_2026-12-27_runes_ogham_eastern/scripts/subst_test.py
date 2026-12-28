"""Free 16-rune substitution with word division, Sö 93 and Vg 19, against enciphered real epitaphs and shuffled runes. usage: subst_test.py <dir with rNNNNN.xml>"""
import sys,re,random,numpy as np,glob,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from runelm import load,M,FU
sys.stdout.reconfigure(encoding='utf8')
D=sys.argv[1]   # folder with the K-samsoek r*.xml pages
recs=load(D); print('records',len(recs))
IX={c:i for i,c in enumerate(FU)}; S=16   # 16 = word boundary
def words(t):
    t=re.sub(r'§\w','',t); t=re.sub(r'[()\[\]]','',t); out=[]
    for w in re.split(r"[\s·:×¤+*'|]+",t):
        r=''.join('R' if c=='ʀ' else c if c in IX else M.get(c,'.') if c not in '-…?' else '.' for c in w)
        if r.strip('.'): out.append(r)
    return out
L=[]; 
for sig,t in recs:
    if sig in('Sö 93','Vg 19'): print(sig,t); continue
    w=words(t)
    if len(w)>=4: L.append(w)
rng=random.Random(5); rng.shuffle(L); hold=L[:300]; tr=L[300:]
print('texts',len(L),'runes',sum(len(x) for w in tr for x in w))
C=[None]*5; O=5
seq=[]
for w in tr:
    s=[S]*(O-1)
    for x in w: s+= [IX.get(c,-1) for c in x]+[S]
    seq.append(s)
P=np.full((1,17),1/17)
for k in range(1,O+1):
    c=np.zeros(17**k)
    for s in seq:
        for i in range(O-1,len(s)):
            g=s[i-k+1:i+1]
            if -1 in g: continue
            v=0
            for a in g: v=v*17+a
            c[v]+=1
    c=c.reshape(-1,17); tot=c.sum(1,keepdims=True); t=(c>0).sum(1,keepdims=True)+1e-9
    P=(c+t*np.tile(P,(17**(k-1)//P.shape[0],1)))/(tot+t)
LP=np.log(P).reshape(-1)
nr=np.random.default_rng(3)
def solve(ws,C=400,steps=2500,fixR=False):
    s=[]
    s=[S]*(O-1)
    for x in ws: s+=[IX.get(c,-1) for c in x]+[S]
    W=np.array([s[i-O+1:i+1] for i in range(O-1,len(s)) if -1 not in s[i-O+1:i+1]])
    pres=sorted({IX[c] for x in ws for c in x if c in IX}); K=len(pres)
    Q=np.array([np.append(nr.permutation(16),16) for _ in range(C)]); Q[0,:16]=range(16)
    def sc(Q):
        a=Q[:,W]; v=a[...,0]
        for j in range(1,O): v=v*17+a[...,j]
        return LP[v].sum(1)
    cur=sc(Q); b=cur.copy(); B=Q.copy(); r=np.arange(C); pr=np.array(pres)
    for t in range(steps):
        T=4*(0.25/4)**(t/steps); i=pr[nr.integers(0,K,C)]; j=nr.integers(0,16,C); N=Q.copy(); N[r,i],N[r,j]=Q[r,j],Q[r,i]
        q=sc(N); ok=nr.random(C)<np.exp(np.minimum(0,(q-cur)/T)); Q[ok]=N[ok]; cur[ok]=q[ok]; im=cur>b; b[im]=cur[im]; B[im]=Q[im]
    o=np.argsort(-b); res=[];seen=set()
    for i in o:
        t=' '.join(''.join(FU[B[i][IX[c]]] if c in IX else '.' for c in x) for x in ws)
        if t not in seen: seen.add(t); res.append((round(float(b[i]),1),t))
        if len(res)>=6: break
    idq=np.append(np.arange(16),16)[None]; return res,float(sc(idq)[0])
T={'Sö 93':'naRrRiR Rlefauin isRnmik a. .urthao thyilR auamnkti ara Rliku itf','Vg 19':'tua rRbur fuen thua isR R..r thuaRnu Rtbrhakr taiR'}
def prep(t): return [''.join('þ' if c=='þ' else c if c in IX else M.get(c,'.') for c in w.replace('th','þ')) for w in t.split()]
import time
for k,t in T.items():
    w=prep(t); n=sum(len(x) for x in w); print('\n==',k,n,w); t0=time.time()
    for nm,ww in (('fwd',w),('rev',[x[::-1] for x in w[::-1]]),('rev in words',[x[::-1] for x in w])):
        r,p=solve(ww); print(nm,'as is',round(p,1)); [print('   ',*x) for x in r[:4]]
    best=solve(w)[0][0][0]; print(time.time()-t0)
    # controls
    ok=[];sc=[]
    h=[x for x in hold if sum(map(len,x))>=n and not any('.' in y for y in x)][:12]
    for x in h:
        y=[]; m=0
        for z in x:
            y.append(z); m+=len(z)
            if m>=n: break
        pm=list(FU); random.Random(7).shuffle(pm); e=[''.join(pm[IX[c]] for c in z) for z in y]
        r,_=solve(e); a=''.join(y); b=r[0][1].replace(' ',''); ok.append(round(sum(p==q for p,q in zip(a,b))/len(a),2)); sc.append(r[0][0])
    print('real epitaphs enciphered: share of runes recovered',ok,'scores',sc)
    sh=[]
    for i in range(12):
        a=[c for z in w for c in z]; random.Random(i).shuffle(a); it=iter(a); y=[''.join(next(it) for _ in z) for z in w]; sh.append(solve(y)[0][0][0])
    print('shuffled scores',sorted(sh))
