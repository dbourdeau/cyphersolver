# usage: align3.py cipherA glossA [cipherB glossB ...] ; places the groups of each letter on its decipherment with key.tsv alone, scores
# key_proposed.tsv, then lets the confirmed values serve as anchors and repeats until nothing changes. Same costs as align2.py.
import sys,re,random,unicodedata,difflib
def load(f): return dict(l.rstrip('\n').split('\t')[:2] for l in open(f) if l[0]!='#' and l.strip())
def N(s):
    s=s.lower().replace('ç','z').replace('ñ','nn')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if c.isalpha() and ord(c)<128)
    s=s.replace('qu','k').replace('h','').replace('x','j')
    s=re.sub('[vb]','u',s); s=re.sub('[jy]','i',s); s=re.sub('c(?=[ei])','s',s).replace('z','s')
    return re.sub(r'(.)\1+',r'\1',s)
def sim(a,b):
    if not a or not b: return float(a==b)
    return 1-lev(a,b)/max(len(a),len(b))
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
from functools import lru_cache
L=lru_cache(None)(lev); INF=1e9; M=14
def readg(f):
    G=[]
    for l in open(f):
        if l[0]=='#' or not l.strip(): continue
        ref,_,b=l.strip().partition(' ')
        G+=[(ref,re.sub('[_^?]','',g)) for g in re.sub(r'\{[^}]*\}',' ',b).split()]
    return G
def place(G,C,K):
    n,m=len(G),len(C)
    D=[[INF]*(m+1) for _ in range(n+1)]; BT=[[0]*(m+1) for _ in range(n+1)]; D[0]=[0.0]+[0.6*j for j in range(1,m+1)]
    vals=[N(K[g]) if g in K else None for _,g in G]
    for i in range(1,n+1):
        v=vals[i-1]
        for j in range(m+1):
            best=INF;b=0
            for k in range(0,min(M,j)+1):
                seg=C[j-k:j]
                c=(L(v,seg) if v is not None else (0.5 if k else 1.0)+0.35*max(0,k-3))
                t=D[i-1][j-k]+c
                if t<best: best=t;b=k
            D[i][j]=best;BT[i][j]=b
        for j in range(1,m+1):
            if D[i][j-1]+0.6<D[i][j]: D[i][j]=D[i][j-1]+0.6;BT[i][j]=-1
    i,j=n,m;seg=[None]*n;skip=[0]*(n+1)
    while i>0:
        b=BT[i][j]
        if b==-1: j-=1;skip[i]+=1;continue
        seg[i-1]=C[j-b:j];j-=b;i-=1
    ok=[v is not None and v!='' and sim(v,s)>=0.6 for v,s in zip(vals,seg)]
    return vals,seg,skip,ok
key=load('key.tsv'); prop={g:v for g,v in load('key_proposed.tsv').items() if g not in key}
docs=[(readg(a),N(' '.join(l for l in open(b) if l[0]!='#'))) for a,b in zip(sys.argv[1::2],sys.argv[2::2])]
def run(p):
    """returns places {code:[(ref,letters)]}, confirmed set, number of rounds"""
    K=dict(key); places={}; r=0
    while True:
        r+=1; new={}
        for G,C in docs:
            vals,seg,skip,ok=place(G,C,K)
            for x in range(1,len(G)-1):
                g=G[x][1]
                if g in p and g not in K and ok[x-1] and ok[x+1] and not skip[x] and not skip[x+1]: new.setdefault(g,[]).append((G[x][0],seg[x]))
        good={g for g,l in new.items() if g not in places and sum(sim(N(p[g]),s)>=0.7 for _,s in l)*2>len(l)}
        for g in new: places.setdefault(g,new[g])
        if r==1: first=set(new)
        if not good: break
        K.update({g:p[g] for g in good})
    conf={g for g in places if sum(sim(N(p[g]),s)>=0.7 for _,s in places[g])*2>len(places[g])}
    return places,conf,first
places,right,first=run(prop)
for G,C in docs:
    vals,seg,skip,ok=place(G,C,key); kn=[a for a,v in zip(ok,vals) if v is not None]
    print(G[0][0],'groups',len(G),'letters of the decipherment',len(C),'with a frozen value',len(kn),'placed %.3f'%(sum(kn)/max(1,len(kn))))
cls=lambda g:'s' if not g[0].isdigit() or len(g)<3 else ('w' if ':' in g else 'u')
R=random.Random(20261225); sh=[]
for _ in range(200):
    p={}
    for c in 'swu':
        a=[g for g in prop if cls(g)==c]; v=[prop[g] for g in a]; R.shuffle(v); p.update(zip(a,v))
    # shuffled lists are scored on the same places as the real list
    sh.append(sum(sum(sim(N(p[g]),s)>=0.7 for _,s in l)*2>len(l) for g,l in places.items()))
print('codes tested',len(places),'(first round',len(first),') confirmed',len(right),'shuffled mean %.2f best %d'%(sum(sh)/200,max(sh)))
def st(g):
    if g in right: return 'confirmed'
    q=[sim(N(prop[g]),x) for _,x in places[g] if x]
    return 'refuted' if q and sum(v<0.5 for v in q)*2>len(q) else 'unclear'
for g in sorted(places): print(g,prop[g],st(g),' '.join(r+'='+s for r,s in places[g]),sep='\t')
print('proposed codes present, untested:',' '.join(sorted({g for G,_ in docs for _,g in G if g in prop}-set(places))))
