import re, sys, json, unicodedata, collections, os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '')  # the folder above tools/
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return s.replace('ij','y')
def groups(f):
    g=[]
    for l in open(D+f):
        if l.startswith('#') or not l.strip(): continue
        g+=l.split()[1:]
    return g
def words(f):
    t=[]
    for l in open(D+f):
        if l.startswith('#'): continue
        l=re.sub(r'^D\d\d ','',l)
        t+=[norm(w) for w in re.split(r'[^A-Za-z0-9\u00c0-\u017f]+',l) if w]
    return t
L={'55':(groups('no55-cipher.txt'),words('no55-decipher.txt')),
   '13':(groups('no13-cipher.txt'),words('no13-decipher.txt')),
   '62':(groups('no62-cipher.txt'),words('no62-decipher.txt'))}
seed={}  # group -> (token, weight, kind)  kind: w whole word, p prefix, s suffix, m middle
for l in open(sys.argv[1]):
    if l.startswith('#') or not l.strip(): continue
    g,t,w=l.split()[:3]
    k='w'
    if t.startswith('-') and t.endswith('-'): k='m'
    elif t.endswith('-'): k='p'
    elif t.startswith('-'): k='s'
    seed[g]=(norm(t.strip('-')),float(w),k)
def m1(g,w,pos,k):
    s=seed.get(g)
    if not s: return 0.0
    t,wt,kind=s
    if k==1:
        if t==w: return 6*wt
        if kind!='w' and t in w: return 1.5*wt
        return -4*wt
    if t==w: return -3*wt
    if kind=='p' or (kind=='w' and pos==0):
        ok=w.startswith(t)
    elif kind=='s' or (kind=='w' and pos==k-1):
        ok=w.endswith(t)
    else: ok=t in w[1:-1] if len(w)>2 else False
    if not ok and kind=='w': ok=t in w
    return (2.5 if ok else -4)*wt
def prior(k,w):
    ke=1 if len(w)<=6 else 1+(len(w)-6)/3.5
    return -0.8*abs(k-ke)
K=7
FW=set('de het en van te der een dat is om die zo al den in op tot aan'.split())
def align(G,W):
    n,m=len(G),len(W); NEG=-1e9
    S=[[NEG]*(m+1) for _ in range(n+1)]; B=[[None]*(m+1) for _ in range(n+1)]
    S[0][0]=0
    for i in range(n+1):
        for j in range(m+1):
            v=S[i][j]
            if v<=NEG/2: continue
            if i<n and v-2.0>S[i+1][j]: S[i+1][j]=v-2.0; B[i+1][j]=('null',i,j)
            if j<m:
                sp=-1.0 if W[j] in FW else -2.5
                if v+sp>S[i][j+1]: S[i][j+1]=v+sp; B[i][j+1]=('skip',i,j)
            if j<m:
                w=W[j]
                for k in range(1,K+1):
                    if i+k>n: break
                    sc=v+prior(k,w)+sum(m1(G[i+p],w,p,k) for p in range(k))
                    if sc>S[i+k][j+1]: S[i+k][j+1]=sc; B[i+k][j+1]=('w',i,j,k)
            for q in (2,3):
                if j+q-1<m and i<n:
                    w2=''.join(W[j:j+q]); s=seed.get(G[i])
                    sc=v-(1.2 if q==2 else 2.2)+(6*s[1] if s and s[0]==w2 else (-4*s[1] if s else 0))
                    if sc>S[i+1][j+q]: S[i+1][j+q]=sc; B[i+1][j+q]=('ph',i,j,q)
    out=[]; i,j=n,m
    if FREE: j=max(range(m+1),key=lambda q:S[n][q])
    while i or j:
        b=B[i][j]
        if b[0]=='null': out.append(('null',[G[b[1]]],None,b[1])); i,j=b[1],b[2]
        elif b[0]=='skip': out.append(('skip',[],W[b[2]],None)); i,j=b[1],b[2]
        elif b[0]=='w': _,i0,j0,k=b; out.append(('w',G[i0:i0+k],W[j0],i0)); i,j=i0,j0
        else: _,i0,j0,q=b; out.append(('ph',[G[i0]],' '.join(W[j0:j0+q]),i0)); i,j=i0,j0
    return out[::-1],S[n][m]

res={}
for name,(G,W) in L.items():
    FREE=(name=='62')
    a,sc=align(G,W); res[name]=a
    used=sum(len(e[2].split()) for e in a if e[2])
    print(f'# {name}: {len(G)} groups, {len(W)} words, {used} used, score {sc:.1f}', file=sys.stderr)
json.dump(res,open(sys.argv[2],'w'))
