# comparer2.py CLE CHIFFRE CLAIR [tirages] : comme suite-074/outils/comparer.py, mais une piece par fichier, et TOUTES les valeurs A et B de la cle sont mesurees (aucune n'est ecrite au-dessus des nombres de ces pieces)
# 1. ancrage SANS la cle, par les mots en clair (et les mots d'epoque) de la lettre ; 2. entre deux ancres, chaque mot chiffre prend 0 a 4 mots du clair ;
# accord = la valeur est exactement le morceau du clair qui lui revient, au meilleur placement ; memes regles pour les cles melangees.
import sys,re,unicodedata,random,functools,difflib
def no(s): return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe')).encode('ascii','ignore').decode())
def mots(t): return [x for x in (no(w) for w in re.split(r"[\s'’.,;:!?=()\-]+",t)) if x]
cle,ftxt,fcl=sys.argv[1:4];N=int(sys.argv[4]) if len(sys.argv)>4 else 5000
K={r[0]:r for r in (l.rstrip('\n').split('\t') for l in open(cle)) if len(r)>3 and r[1] in 'ABC'}
t=open(ftxt).read()
t=re.sub(r'(?<=[a-zé])=\n=?','',t);t=re.sub(r'-\s*\n','-',t).replace('1mo.','').replace('2do','')
items=[]
for m in re.finditer(r"([A-Z]?\d+(?:-(?:[A-Z]?\d+|[a-z]{1,3}\b))*)\.?(\{[^}]*\})?|([^\W\d_]+)",t):
    if m[2]: items+=[('W',w) for w in mots(m[2])]
    elif m[1]: items.append(('N',m[1].split('-')))
    else: items+=[('W',w) for w in mots(m[3])]
c=open(fcl).read();c=re.sub(r'#.*','',c);c=re.sub(r'(?m)^\S+\.\w+: ?','',c);c=re.sub(r'[=\-„"]\s*\n\s*[=„"]?','',c)
P=mots(c)
def pareil(a,b): return a==b or (len(a)>4 and len(b)>4 and difflib.SequenceMatcher(None,a,b).ratio()>=.8)
W=[i for i,x in enumerate(items) if x[0]=='W']
paires=[(i,j) for i in W for j in range(len(P)) if pareil(items[i][1],P[j])]
S=[0]*len(paires);B=[-1]*len(paires)
for q,(i,j) in enumerate(paires):
    g=min(len(P[j]),6);S[q]=g
    for r in range(q):
        a,b=paires[r]
        if a<i and b<j:
            v=S[r]+g-.5*abs((i-a)-(j-b))
            if v>S[q]: S[q]=v;B[q]=r
an=[];q=max(range(len(S)),key=S.__getitem__) if S else -1
while q>=0: an.append(paires[q]);q=B[q]
an.reverse()
print('mots en clair de la lettre',len(W),'; retrouves dans l ordre',len(an),'; mots du clair',len(P))
if an:
    d=[i for i in W if an[0][0]<=i<=an[-1][0]]
    print('etendue : mots de la lettre',an[0][0],'a',an[-1][0],'sur',len(items),'; du clair',an[0][1],'a',an[-1][1],'; PART RETROUVEE dans l etendue',len(an),'/',len(d),round(len(an)/len(d),3))
segs=[]
for (a,b),(i,j) in zip(an,an[1:]):
    it=items[a+1:i]
    if any(x[0]=='N' for x in it): segs.append((it,P[b+1:j]))
def eg(v,s): return v==s or (v in('d','de') and s in('d','de'))
def mot(parts,s):
    @functools.lru_cache(None)
    def f(k,p):
        if k==len(parts): return (0,()) if p==len(s) else (-9,())
        b=(-9,())
        for e in range(p+1,len(s)-(len(parts)-k-1)+1):
            z=s[p:e];o=bool(parts[k][1]) and eg(parts[k][1],z);r=f(k+1,e)
            v=r[0]+(1 if o else 0)
            if r[0]>-5 and v>b[0]: b=(v,((parts[k][0],z,o),)+r[1])
        return b
    return f(0,0)
memo={}
def aligner(V):
    out=[]
    for it,pl in segs:
        L=[(('=',x[1]),) if x[0]=='W' else tuple((p,V.get(p)) if re.search(r'\d',p) else ('=',no(p)) for p in x[1]) for x in it]
        n,m=len(L),len(pl);T=[[None]*(m+1) for _ in range(n+1)];T[0][0]=(0,())
        def met(a,b,v,h):
            if T[a][b] is None or T[a][b][0]<v: T[a][b]=(v,h)
        for a in range(n+1):
            for b in range(m+1):
                if T[a][b] is None: continue
                s,h=T[a][b]
                if b<m: met(a,b+1,s-.6,h)
                if a<n:
                    met(a+1,b,s-.6,h+tuple((p,'',False) for p,_ in L[a]))
                    for k in range(1,min(4,m-b)+1):
                        key=(L[a],tuple(pl[b:b+k]))
                        if key not in memo: memo[key]=mot(L[a],''.join(pl[b:b+k]))
                        u=memo[key]
                        if u[0]>=0: met(a+1,b+k,s+u[0]-.3*(k-1),h+u[1])
        out.append([x for x in T[n][m][1] if x[0]!='='])
    return out
ctx=set(K)
V={x:no(K[x][2]) for x in K}
def compte(al,f):
    r=[x for s in al for x in s if f(x[0])]
    return sum(x[2] for x in r),len(r)
al=aligner(V)
for (it,pl),s in zip(segs,al): print('  ',' '.join(pl),' <= ',' '.join(f"{a}[{K[a][2]+'|'+K[a][1] if a in K else '-'}]{'=' if o else '/'}{z}" for a,z,o in s))
for g in 'ABC':
    f=lambda x:x in ctx and K[x][1]==g
    a,n=compte(al,f);u={x[0] for s in al for x in s if f(x[0])};ok={x for x in u if all(y[2] for s in al for y in s if y[0]==x)}
    print('contexte',g,'places',a,'/',n,'; nombres',len(ok),'/',len(u))
a,n=compte(al,lambda x:x in K and x not in ctx);print('valeurs d epoque, places',a,'/',n)
f=lambda x:x in ctx and K[x][1] in 'AB'
a,n=compte(al,f);b,m=compte(al,lambda x:x in ctx)
print('MESURE contexte A+B',a,'/',n,round(a/n,3) if n else '-','; A+B+C',b,'/',m,round(b/m,3) if m else '-')
random.seed(20261224);t1=[];pre={x[0] for s in al for x in s};pool=sorted(ctx&pre)
for _ in range(N if n else 0):
    q=[V[x] for x in pool];random.shuffle(q);U=dict(V);U.update(zip(pool,q))
    t1.append(compte(aligner(U),f)[0]/n)
    if len(memo)>400000: memo.clear()
if t1: print('temoins',N,'cles melangees : moyenne',round(sum(t1)/N,3),'maximum',round(max(t1),3))
