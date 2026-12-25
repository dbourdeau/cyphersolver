#!/usr/bin/env python3
"""Aligneur deterministe chiffre/clair, extension de table et mesures (Van Haeften, protocole du 23/12/2026)."""
import re,unicodedata,random
import numpy as np
def norm(s):
    s=unicodedata.normalize('NFD',s.lower())
    s=''.join(c for c in s if 'a'<=c<='z').replace('j','i').replace('v','u').replace('y','i')
    return s.replace('ii','i')   # ij = y
def groups(paths):
    """liste de groupes ; '|' = feuille manquante (saut libre)"""
    g=[]
    for p in paths:
        if p=='|': g.append('|'); continue
        for l in open(p,encoding='utf-8'):
            if not re.match(r'L\d+\s',l): continue
            for t in l.split('#')[0].split()[1:]:
                t=re.sub(r'\[.*?\]','',t).rstrip('?')
                if re.match(r'\d',t): g.append(t)
    return g
def clear(paths):
    """lettres normalisees et positions de debut de mot ; les cesures 'x-' de fin de ligne sont recollees"""
    txt=''
    for p in paths:
        LL=[l for l in open(p,encoding='utf-8') if l.strip() and l[0]!='#']
        if any(re.match(r'L\d+\s',l) for l in LL): LL=[l for l in LL if re.match(r'L\d+\s',l)]
        for l in LL:
            l=re.sub(r'^L\d+\s+','',l.rstrip('\n')).split(' #')[0].strip()
            l=re.sub(r'\[\.\.\.\]|\[…\]',' ',l)
            if re.search(r'[A-Za-z][-=]$',l): txt+=l[:-1].rstrip()
            else: txt+=l+' '
    C='';B=set()
    for w in re.split(r"[\s.,;:!?()\[\]/—–-]+",txt):
        n=norm(w)
        if n: B.add(len(C)); C+=n
    B.add(len(C)); return C,B
def load(path):
    T={}
    for l in open(path,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p=l.rstrip('\n').split('\t')
        if p[0]=='code' or len(p)<3: continue
        T[p[0]]=(norm(p[1]),{'sûr':'sure','sure':'sure','probable':'probable','nul':'null','null':'null'}.get(p[2].strip(),'unknown'))
    return T
def lev(a,b):
    q=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        r=[i]
        for j,y in enumerate(b,1): r.append(min(q[j]+1,r[-1]+1,q[j-1]+(x!=y)))
        q=r
    return q[-1]
K=16
def align(G,C,B,T):
    """programmation dynamique : a chaque groupe une tranche (0..K lettres) du clair, ordre conserve.
    rend [(groupe,debut,fin,etat)], etat = match / fuzzy / free"""
    n=len(C); NEG=-1e9
    isB=np.array([1.0 if i in B else 0.0 for i in range(n+1)])
    F=np.zeros(n+1); hist=[]; c=0.8; idx=np.arange(n+1)
    def skip(F,c):
        A=F+c*idx; m=np.maximum.accumulate(A); src=np.maximum.accumulate(np.where(A>=m,idx,0)); return m-c*idx,src
    occ={}
    def where(v):
        if v not in occ:
            occ[v]=[i for i in range(n-len(v)+1) if C.startswith(v,i)]
        return occ[v]
    fz={}
    def fuzzy(v):
        if v not in fz:
            r=[]
            if len(v)>=4:
                k=len(v)//4
                for L in range(len(v)-1,len(v)+2):
                    for i in range(n-L+1):
                        if C[i:i+L]!=v and lev(v,C[i:i+L])<=k: r.append((i,L))
            fz[v]=r
        return fz[v]
    for g in G:
        P,src=skip(F,0.0 if g=='|' else c)
        N=np.full(n+1,NEG); bk=np.zeros(n+1,int); st=np.zeros(n+1,int)
        v,s=T.get(g,('','unknown'))
        if g=='|': hist.append((src,np.arange(n+1),np.full(n+1,9))); F=P; continue
        if s=='null': pen=[0.0]+[-6.0]*K
        else:
            base=-3.0 if s=='sure' and v else (-1.0 if s=='probable' and v else 0.0)
            pen=[base-1.5,base-0.3]+[base-(0.3*(k-8) if k>8 else 0) for k in range(2,K+1)]
        for k in range(K+1):
            S=np.full(n+1,NEG); S[k:]=P[:n+1-k]+pen[k]
            if k and s!='null': S[k:]+=0.3*isB[:n+1-k]+0.3*isB[k:]
            u=S>N; N=np.where(u,S,N); bk=np.where(u,idx-k,bk); st=np.where(u,0,st)
        if v and s in('sure','probable'):
            w=1.0 if s=='sure' else 0.5
            for i in where(v):
                j=i+len(v); x=P[i]+w*(len(v)+1)+0.3*isB[i]+0.3*isB[j]
                if x>N[j]: N[j]=x;bk[j]=i;st[j]=1
            for i,L in fuzzy(v):
                j=i+L; x=P[i]+w*(len(v)-2)
                if x>N[j]: N[j]=x;bk[j]=i;st[j]=2
        hist.append((src,bk,st)); F=N
    j=int(np.argmax(F)); out=[]
    for g,(src,bk,st) in zip(reversed(G),reversed(hist)):
        i=int(bk[j]); e=int(st[j])
        if e!=9: out.append((g,i,j,('free','match','fuzzy')[e]))
        j=int(src[i])
    return out[::-1],float(F.max())
def propose(pieces,T):
    """pieces={nom:(G,C,B)} ; rend {code:[(nom,rang,tranche,serre,bord,etat)]}.
    serre = voisins immediats sure et exacts, contigus, totalisant >=4 lettres"""
    prop={}
    for nm,(G,C,B) in pieces.items():
        A,_=align(G,C,B,T)
        for r,(g,i,j,e) in enumerate(A):
            ok=False
            if 0<r<len(A)-1:
                a,b=A[r-1],A[r+1]
                ok=(a[3]=='match' and b[3]=='match' and T[a[0]][1]=='sure' and T[b[0]][1]=='sure'
                    and a[2]==i and b[1]==j and (a[2]-a[1])+(b[2]-b[1])>=4)
            prop.setdefault(g,[]).append((nm,r,C[i:j],ok,(i in B)+(j in B),e))
    return prop
def extend(pieces,T0,rounds=6):
    """regle automatique, sans retouche a la main"""
    T=dict(T0); log={}
    for _ in range(rounds):
        prop=propose(pieces,T); N=dict(T0); log={}
        for g,o in prop.items():
            v,s=T0.get(g,('','unknown'))
            sp=[x[2] for x in o]; cnt={}
            for x in sp: cnt[x]=cnt.get(x,0)+1
            top=max(sorted(cnt),key=lambda x:(cnt[x],any(y[3] for y in o if y[2]==x),len(x)))
            if s=='null': continue
            if s=='sure' and v:
                bad=[x for x in o if x[5]=='free' and x[3]]
                if len(bad)>=2 and len(bad)>sum(x[5]!='free' for x in o): N[g]=(v,'probable'); log[g]='retrograde'
                continue
            tight=[x for x in o if x[3] and x[2]==top]
            if top and cnt[top]>=2 and cnt[top]*3>=2*len(o): N[g]=(top,'sure'); log[g]=f'repete {cnt[top]}/{len(o)}'
            elif top and len(o)==1 and tight: N[g]=(top,'sure'); log[g]='serre entre deux surs'
            elif top and tight and cnt[top]*3>=2*len(o): N[g]=(top,'sure'); log[g]='serre'
            elif top: N[g]=(top,'probable'); log[g]=f'propose {cnt[top]}/{len(o)}'
        if N==T: break
        T=N
    return T,log,propose(pieces,T)
def sub(r,C,k):
    p=[0]*(len(C)+1)
    for i,a in enumerate(r,1):
        c=[i]
        for j,b in enumerate(C,1): c.append(min(p[j]+1,c[-1]+1,p[j-1]+(a!=b)))
        p=c
    return min(p)<=k
def runs(V,G):
    o=[];c=''
    for g in G+['|']:
        if g in V: c+=V[g]
        else:
            if len(c)>=5: o.append(c)
            c=''
    return o
def m_runs(V,G,C,strict=False,n=200,seed=1798):
    def rate(V):
        R=runs(V,G); return (sum((r in C) if strict else sub(r,C,len(r)//5) for r in R)/len(R) if R else 0.0),len(R)
    s,nR=rate(V); rnd=random.Random(seed); cs=sorted(V); vs=[V[c] for c in cs]; q=[]
    for _ in range(n): w=vs[:]; rnd.shuffle(w); q.append(rate(dict(zip(cs,w)))[0])
    q.sort(); return s,nR,q[int(.99*n)-1],sum(q)/n
def m_new(Tb,Tn,G,C,B,n=200,seed=1798):
    """valeurs nouvelles (sure dans Tn, pas dans Tb) : part des groupes concernes ou la valeur exacte tombe
    a sa place dans l'alignement, contre n permutations des seules valeurs nouvelles"""
    new=sorted({g for g in G if Tn.get(g,('',''))[1]=='sure' and Tb.get(g,('',''))[1]!='sure'})
    allnew=sorted(g for g in Tn if Tn[g][1]=='sure' and Tb.get(g,('',''))[1]!='sure')
    occ=sum(g in new for g in G)
    def f(T):
        A,_=align(G,C,B,T); return sum(1 for g,i,j,e in A if g in new and e=='match')/max(occ,1)
    keep={g:x for g,x in Tn.items() if x[1] in('sure','null')}
    s=f(keep); rnd=random.Random(seed); q=[]; vs=[Tn[g][0] for g in allnew]
    for _ in range(n):
        w=vs[:]; rnd.shuffle(w); T=dict(keep)
        for g,v in zip(allnew,w): T[g]=(v,'sure')
        q.append(f(T))
    q.sort(); return s,occ,len(new),q[int(.99*n)-1],sum(q)/n
