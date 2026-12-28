"""Free substitution plus one null rune (each rune tried as the null), Sö 93 and Vg 19, with enciphered epitaphs and shuffled runes as controls. Built on subst_test.py. usage: nullsubst_test.py <dir with rNNNNN.xml>"""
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

def strip(ww,r): return [y for y in (x.replace(r,'') for x in ww) if y]
def best(ww):
    out=[]
    for r in sorted({c for x in ww for c in x if c in IX}):
        v=strip(ww,r); n=sum(map(len,v))
        if n<0.6*sum(map(len,ww)): continue
        q=solve(v,C=120,steps=1500)[0][0]; out.append((q[0]/(n+len(v)),r,q[1]))
    return max(out)
for k,t in T.items():
    w=prep(t); n=sum(map(len,w)); print('\n==',k,n); b=best(w); print('text',round(b[0],3),b[1:])
    print('text reversed in words',*best([x[::-1] for x in w]))
    ok=[]; sc=[]
    for x in [x for x in hold if sum(map(len,x))>=n and not any('.' in y for y in x)][:12]:
        y=[]; m=0
        for z in x:
            y.append(z); m+=len(z)
            if m>=0.85*n: break
        rg=random.Random(m); pm=list(FU); rg.shuffle(pm); plain=''.join(y); free=[c for c in FU if c not in plain]
        if not free: continue
        nul=pm[IX[free[0]]]; e=[]
        for z in y:
            c=''.join(pm[IX[q]] for q in z)
            for _ in range(max(1,round(len(z)*.18))): i=rg.randint(0,len(c)); c=c[:i]+nul+c[i:]
            e.append(c)
        q=best(e); d=q[2].replace(' ',''); ok.append((q[1]==nul,round(sum(p==r for p,r in zip(plain,d))/len(plain),2))); sc.append(round(q[0],3))
    print('epitaphs with a null, enciphered (null found, share recovered)',ok,sorted(sc))
    sh=[]
    for i in range(20):
        a=[c for z in w for c in z]; random.Random(i).shuffle(a); it=iter(a); sh.append(round(best([''.join(next(it) for _ in z) for z in w])[0],3))
    print('shuffled',sorted(sh))
