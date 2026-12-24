import sys,re,random,unicodedata,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comp_cables import load
D=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 2000
def nz(w): return re.sub(r'[^a-z0-9/%]','',''.join(c for c in unicodedata.normalize('NFD',w.lower()) if not unicodedata.combining(c)))
def norm(w):
    w=nz(w); return 'ud' if w in('usted','ud','vd') else w
C=load(D+'/cables_1.txt'); C.update(load(D+'/cables_3.txt'))
cab={}
for k,v in C.items(): cab.setdefault(k.split('.')[0],[]).extend(norm(w) for w in v)
def clairs():
    d={};c=None
    for f in('clears_1.txt','clears_3.txt'):
        for l in open(f'{D}/{f}',encoding='utf8'):
            m=re.match(r'\[(\d+)\.',l)
            if m: c=m.group(1); d.setdefault(c,''); continue
            if l[:2] in('H:','S:') or not c: continue
            d[c]+=l
    r={}
    for k,t in d.items():
        t=re.sub(r'\{x:[^}]*\}','',t); t=re.sub(r'\{ins:([^}]*)\}',r'\1',t); t=re.sub(r'-\n\s*','',t)
        r[k]=[x for x in(norm(w) for w in re.split(r'[\s:;,]+|\.(?=[A-Za-z])',t)) if x]
    return r
CL=clairs()
CL['145']=[norm(w) for w in 'SPEYER BROS PREGUNTANME SI BONOS ESTADO DURANGO NECESITAN Y TIENEN APROBACION GOBIERNO FEDERAL'.split()]
CL['234']=[norm(w) for w in 'SALGO ESTA NOCHE HASTA NUEVO AVISO DIRIJAME CABLEGRAMAS CUIDADO LEGACION DE MEXICO EN PARIS'.split()]
P={}
for l in open(D+'/paires.tsv'):
    a,b=l.split(); P[a]=a if b=='GLOSE' else b
def cle():
    K={}
    for f in('cle_1899_1900.tsv','cle_nunez_key.tsv'):
        for l in open(f'{D}/{f}',encoding='utf8'):
            if l[0]=='#' or l.startswith('code\t'): continue
            t=l.rstrip('\n').split('\t'); c=norm(t[0]) if ' ' not in t[0] else None
            if c and '[' not in t[1]: K.setdefault(c,t[1])
    return K
def acc(v,w):
    vs=[norm(x) for x in re.split(r'[\s,]+',v) if norm(x)]
    if len(vs)==1:
        a=vs[0]
        if a==w: return True
        return len(a)>=4 and len(w)>=4 and a[:max(4,min(len(a),len(w))-2)]==w[:max(4,min(len(a),len(w))-2)]
    return any(len(a)>=4 and acc(a,w) for a in vs)
def mesure(K,cache={},det=None):
    ok=n=0
    for a,b in P.items():
        X,Y=cab[a],CL[b]
        # LCS creuse pondérée
        import bisect
        best=[(0,-1,None)]; 
        pos=cache.setdefault(('pos',b),{})
        if not pos:
            for j,w in enumerate(Y): pos.setdefault(w,[]).append(j)
        L=[0]*(len(Y)+1); bt=[None]*(len(Y)+1)
        # L[j]: meilleur score sur Y[:j]
        for i,x in enumerate(X):
            js={j:0 for j in pos.get(x,())}
            if x in K:
                kk=(K[x],b)
                if kk not in cache: cache[kk]=[j for j,w in enumerate(Y) if acc(K[x],w)]
                for j in cache[kk]: js.setdefault(j,1)
            up={}
            for j,t in js.items():
                s=L[j]+1
                if s>L[j+1]: up[j+1]=(s,(i,j,t,bt[j]))
            if up:
                cur=None
                for q in range(min(up),len(Y)+1):
                    if q in up and (cur is None or up[q][0]>cur[0]): cur=up[q]
                    if cur and cur[0]>L[q]: L[q],bt[q]=cur
        m={}; z=bt[-1]
        while z: m[z[0]]=(z[1],z[2]); z=z[3]
        for i,x in enumerate(X):
            if x in K:
                if i in m and m[i][1]==0: continue
                n+=1; g=i in m; ok+=g
                if det is not None: det.append((a,x,K[x],Y[m[i][0]] if g else '-'))
    return ok,n
if __name__=='__main__':
    K=cle(); det=[]; ok,n=mesure(K,det=det)
    print('cle',len(K),'| accord',ok,'/',n,round(ok/n,3))
    rnd=random.Random(1910); ks=list(K); vs=[K[k] for k in ks]; T=[]
    for _ in range(N):
        rnd.shuffle(vs); a,b=mesure(dict(zip(ks,vs))); T.append(a/b)
    T.sort(); print('temoins',N,'max',round(T[-1],3),'mediane',round(T[N//2],3))
    for a,x,v,w in det:
        if w=='-': print('ECART',a,x,v)
