"""k4lib.py - table 3865 (Deboli) : apprentissage des valeurs par alignement chiffre <-> clair (lois de valeurs par groupe,
frontieres de mots du clair, ordre alphabetique du code) et decodage par faisceau (modele de langue a caracteres, espaces compris).
Un groupe jamais vu recoit des mots du lexique compris alphabetiquement entre ses voisins connus (valeur 'deduite')."""
import re,math,collections,unicodedata,bisect,gzip,json
from functools import lru_cache
def nrm(s,digits=True):
    s=s.lower(); s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if not unicodedata.combining(c))
    s=s.replace('œ','oe').replace('æ','ae').replace('y','i').replace('j','i').replace('v','u').replace('w','u')
    return re.sub('[^a-z0-9]' if digits else '[^a-z]',' ',s)
def rd_cip(fn):
    out=[]
    for l in open(fn,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        for g in l.split()[1:]:
            g=g.replace('|','').rstrip('?')
            if not g or g.startswith('N'): continue
            if g=='2345': return out
            out.append(g)
    return out
def rd_clr(fn,tag=None):
    t=[]
    for l in open(fn,encoding='utf-8'):
        if l.startswith('#'): continue
        if tag:
            if l.startswith(tag+'\t'): t.append(l.split('\t',1)[1])
        else: t.append(l)
    return ' '.join(nrm(' '.join(t).replace('{ILL}',' ')).split())
def base(g): return re.sub(r'[a-z½]+$','',g)
def isnul(g): b=base(g); return b=='3865' or (b.isdigit() and len(b)==1)
@lru_cache(maxsize=400000)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
def read_key(fn):
    K={}
    for l in open(fn,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p=l.rstrip('\n').split('\t')
        if p[0][:1].isdigit(): K[p[0]]=['']if p[1]=='NUL' else p[1].split('|')
    return K
def anchors(D,mn=2,mp=0.6):
    """ancres d'ordre : (numero, valeur lettres) en sous-suite croissante, par bloc 100-2399 et 3400-3899."""
    res={}
    for B,(a,b) in {'I':(100,2399),'II':(3400,3899)}.items():
        it=[]
        for g,c in D.items():
            if not g.isdigit() or not a<=int(g)<=b: continue
            n=sum(c.values()); v,k=c.most_common(1)[0]; w=v.replace(' ','')
            if n>=mn and k/n>=mp and w and w.isalpha(): it.append((int(g),w,n))
        it.sort()
        # sous-suite croissante de poids maximal
        best=[]; pr=[]
        for i,(n,w,k) in enumerate(it):
            m=0; q=-1
            for j in range(i):
                if it[j][1]<=w and best[j]>m: m=best[j]; q=j
            best.append(m+min(k,5)); pr.append(q)
        out=[]; i=max(range(len(it)),key=lambda x:best[x]) if it else -1
        while i>=0: out.append(it[i][:2]); i=pr[i]
        res[B]=out[::-1]
    return res
def bounds(A,g):
    b=base(g)
    if not b.isdigit(): return None
    n=int(b); B='I' if 100<=n<=2399 else 'II' if 3400<=n<=3899 else None
    if not B or not A[B]: return None
    L=A[B]; k=bisect.bisect_left(L,(n,'')) 
    lo=L[k-1][1] if k>0 else 'a'
    hi=L[k][1] if k<len(L) else 'zz'
    return lo,hi
def align(gs,D,A,T,st):
    """gs groupes ; D lois ; T lettres du clair ; st[i]=1 si frontiere de mot avant i. -> intervalles"""
    m=len(T); prev={0:0.0}; back=[]
    pre=[0]*(m+2)
    for i in range(m+1): pre[i+1]=pre[i]+st[i]
    cache={}
    for g in gs:
        if g in cache: kind=cache[g]
        else:
            if isnul(g): kind=('P',None,None,None)
            else:
                c=D.get(g); half=0
                if c is None and base(g) in D and base(g)!=g:
                    c=D[base(g)]; half=1
                if c:
                    n=sum(c.values()); d=collections.Counter()
                    for v,k in c.items(): d[v.replace(' ','')]+=k
                    vs=[(v,-math.log(k/(n+0.5))+half*1.0) for v,k in d.most_common(6)]
                    kind=('K',vs,None,{})
                else: kind=('U',None,None,{})
                bd=bounds(A,g); kind=(kind[0],kind[1],bd,kind[3])
            cache[g]=kind
        t,vs,bd,mem=kind; cur={}; bk={}
        if t=='P': 
            back.append({j:(j,0) for j in prev}); continue
        for j,d in prev.items():
            for l in range(0,16):
                if j+l>m: break
                s=T[j:j+l]
                c=mem.get(s)
                if c is None:
                    c=6.0+0.12*l+(1.5 if l==0 else 0)
                    if bd and l and not(bd[0][:1]<=s[0]<=bd[1][:1]): c+=2.5
                    if vs:
                        c+=2.0
                        for v,p in vs:
                            if abs(len(v)-l)<=3: 
                                x=p+(2.2*lev(v,s) if v!=s else 0)
                                if x<c: c=x
                    mem[s]=c
                if l:
                    ib=pre[j+l]-pre[j+1]; c=c+0.6*ib+(0 if st[j+l] else 0.5)
                x=d+c
                if x<cur.get(j+l,1e9): cur[j+l]=x; bk[j+l]=(j,l)
        b=min(cur.values()); prev={j:d for j,d in cur.items() if d<=b+28}; back.append(bk)
    j=min(prev,key=lambda x:prev[x]); sp=[]
    for i in range(len(gs)-1,-1,-1):
        pj,l=back[i][j]; sp.append((pj,pj+l)); j=pj
    return sp[::-1]
def mark(T,st,a,b):
    if a==b: return ''
    s=' ' if st[a] else ''
    for i in range(a,b):
        if i>a and st[i]: s+=' '
        s+=T[i]
    return s+(' ' if st[b] else '')
def learn(pairs,K0,iters=5,log=None):
    """pairs: [(groupes, clair espace)] ; K0: cle initiale {g:[v..]}"""
    data=[]
    for gs,c in pairs:
        T=''; st=[]
        for w in c.split(): st+= [1]+[0]*(len(w)-1); T+=w
        st.append(1); data.append((gs,T,st))
    D={g:collections.Counter({v:2.0/len(vs) for v in vs}) for g,vs in K0.items()}
    for it in range(iters):
        A=anchors(D); N=collections.defaultdict(collections.Counter); ok=tot=0
        for gs,T,st in data:
            sp=align(gs,D,A,T,st)
            ex=[]
            for g,(a,b) in zip(gs,sp):
                c=D.get(g); ex.append(isnul(g) or bool(c and T[a:b] in {v.replace(' ','') for v in c}))
            for i,(g,(a,b)) in enumerate(zip(gs,sp)):
                if isnul(g): continue
                tot+=1; ok+=ex[i]
                near=(i==0 or ex[i-1])+(i+1>=len(gs) or ex[i+1])
                N[g][mark(T,st,a,b)]+= 1.0 if near==2 else 0.6 if near==1 else 0.25
        D={}
        for g,c in N.items():
            n=sum(c.values())
            d=collections.Counter({v:k for v,k in c.items() if k>=0.12*n or k>=2})
            if d and n>=0.5: D[g]=d
        if log: log('it %d groupes %d exacts %.3f entrees %d'%(it,tot,ok/tot,len(D)))
    return D
# ---- modele de langue
class LM:
    def __init__(s,texts,lex,n=6,wlex=0.02):
        s.n=n; s.c=[collections.defaultdict(collections.Counter) for _ in range(n)]
        for t in texts: s.add(' '+' '.join(re.sub('[^a-z ]','',t).split())+' ',1.0)
        for w,f in lex.items():
            if len(w)>1 and f>=5: s.add(' '+w+' ',wlex*math.log(f)**2,first=1)
        s.tot=[{h:(sum(c.values()),len(c)) for h,c in L.items()} for L in s.c]; s.mem={}
    def add(s,t,w,first=0):
        for i in range(1,len(t)):
            for k in range(s.n):
                if i-k<0: break
                s.c[k][t[i-k:i]][t[i]]+=w
    def lp(s,h,x):
        h=h[-(s.n-1):]; key=(h,x); r=s.mem.get(key)
        if r is not None: return r
        p=1/28
        for k in range(0,len(h)+1):
            hh=h[len(h)-k:]; t=s.tot[k].get(hh)
            if not t: break
            lam=t[0]/(t[0]+t[1]); p=lam*s.c[k][hh].get(x,0)/t[0]+(1-lam)*p
        r=math.log(p); s.mem[key]=r; return r
    def score(s,h,t):
        r=0
        for x in t:
            if x.isdigit(): r-=3; h+=x; continue
            r+=s.lp(h,x); h=(h+x)[-6:]
        return r,h
class Decoder:
    def __init__(s,D,lm,lex,wl=1.0,infer=True,bon=2.2):
        s.bon=bon
        s.D=D; s.lm=lm; s.wl=wl; s.A=anchors(D); s.infer=infer
        s.words=sorted(w for w,f in lex.items() if len(w)>1 and f>=8); s.lex=lex; s.mem={}
    def cands(s,g):
        r=s.mem.get(g)
        if r is not None: return r
        if isnul(g): r=[('',0.0,'N')]
        else:
            c=s.D.get(g); r=[]; src='K'
            n=0
            if c:
                n=sum(c.values())
                for v,k in c.most_common(8): r.append((v,-math.log(k/(n+1.0)),'K'))
            elif base(g) in s.D and base(g)!=g:
                c=s.D[base(g)]; n0=sum(c.values())
                for v,k in c.most_common(4):
                    p=-math.log(k/(n0+1.0)); r.append((v,p+0.7,'B')); w=v.strip()
                    if len(w)>1: r.append(((' ' if v[:1]==' ' else '')+w[:-1],p+1.2,'B'))
                    if len(w)>2: r.append(((' ' if v[:1]==' ' else '')+w[:-2],p+1.7,'B'))
            if s.infer and n<2.5:
                bd=bounds(s.A,g)
                if bd:
                    lo,hi=bd; i=bisect.bisect_left(s.words,lo); j=bisect.bisect_right(s.words,hi+'~')
                    ws=[w for w in s.words[i:j] if lo<=w<=hi]
                    Z=sum(s.lex[w]**0.7 for w in ws) or 1
                    top=sorted(ws,key=lambda w:-s.lex[w])[:60]
                    for w in top: r.append((' '+w+' ',2.0+n-math.log(s.lex[w]**0.7/Z),'I'))
            r.append(('',5.0,'?'))
        s.mem[g]=r; return r
    def decode(s,gs,width=250):
        beam=[(0.0,' ',True,None)]  # cout, historique, frontiere demandee(True/False/None), chaine arriere
        for g in gs:
            cs=s.cands(g); nxt={}
            for cost,h,tr,bk in beam:
                for v,p,src in cs:
                    if v=='':
                        c=cost+p; key=(h,tr)
                        if key not in nxt or c<nxt[key][0]: nxt[key]=(c,h,tr,(bk,(g,'',src)))
                        continue
                    ld=v[0]==' '; w=v.strip(); trl=v[-1]==' '
                    opts=[(True,0.0)] if (ld and tr) else [(False,0.0)] if (not ld and not tr) else [(True,0.9),(False,0.9)]
                    for sp,pc in opts:
                        t=(' ' if sp and h[-1]!=' ' else '')+w
                        l,h2=s.lm.score(h,t); c=cost+p+pc-s.wl*(l+s.bon*len(t)); key=(h2,trl)
                        if key not in nxt or c<nxt[key][0]: nxt[key]=(c,h2,trl,(bk,(g,(' ' if sp else '')+w,src)))
            beam=sorted(nxt.values(),key=lambda x:x[0])[:width]
        c,h,tr,bk=beam[0]; out=[]
        while bk: out.append(bk[1]); bk=bk[0]
        return c,out[::-1]
def load_lex(fn):
    L=collections.Counter()
    for w,f in json.load(gzip.open(fn)).items():
        x=nrm(w,False).strip()
        if x and ' ' not in x: L[x]+=f
    return L
