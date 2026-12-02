import sys,os,json,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
NULLISH=set()
def lev(a,b):
    if a==b: return 0
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        c=[i]
        for j,cb in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(ca!=cb)))
        p=c
    return p[-1]
def load_passages(tfile, gdirs, pages):
    N={}
    for l in open(tfile):
        lid,t=l.rstrip('\n').split('\t'); N[lid]=[x for x in t.split() if x!='#']
    G={}
    for d in gdirs: G.update(read_gloss(d))
    P={}
    for lid in sorted(N):
        pg=page(lid)
        if pg not in pages: continue
        P.setdefault(pg,[[],''])[0].extend(N[lid])
    for lid in sorted(G):
        pg=page(lid)
        if pg not in pages or pg not in P: continue
        for s in G[lid]:
            if s[0]!='CLEAR' and s[1]: P[pg][1]+=norm(s[1])
    return P
def align(codes,s,key,UNK=0.6,SKIP=0.9,EMPTY=1.0,MAXL=18,PER=0.3):
    n,m=len(codes),len(s); INF=1e9
    D=[[INF]*(m+1) for _ in range(n+1)]; B=[[None]*(m+1) for _ in range(n+1)]
    D[0][0]=0
    for j in range(1,m+1): D[0][j]=j*SKIP; B[0][j]=(0,j-1,None)
    for i in range(1,n+1):
        c=codes[i-1]; v=key.get(c) or None
        for j in range(m+1):
            best=D[i][j]; bb=B[i][j]
            if j>0 and D[i][j-1]+SKIP<best: best=D[i][j-1]+SKIP; bb=(i,j-1,None)
            if v is not None:
                lo=max(0,j-len(v)-2); hi=j-max(0,len(v)-2)
                for k in sorted(set(range(max(0,lo),hi+1))|{j}):
                    if k<0 or k>j: continue
                    cost=D[i-1][k]+lev(v,s[k:j])
                    if cost<best: best=cost; bb=(i-1,k,c)
            else:
                for k in range(max(0,j-MAXL),j+1):
                    cost=D[i-1][k]+(EMPTY if k==j else UNK+PER*(j-k))
                    if cost<best: best=cost; bb=(i-1,k,c)
            D[i][j]=best; B[i][j]=bb
    # backtrack
    i,j=n,m; asg=[]
    while i>0 or j>0:
        pi,pj,c=B[i][j]
        if c is not None: asg.append((c,s[pj:j]))
        i,j=pi,pj
    return D[n][m],asg[::-1]
def build_key(P,init,iters=6):
    key=dict(init)
    for it in range(iters):
        cnt=collections.defaultdict(collections.Counter)
        tot=0
        for pg,(codes,s) in P.items():
            sc,asg=align(codes,s,{k:v for k,v in key.items()})
            tot+=sc
            for c,sub in asg: cnt[c][sub]+=1
        new={}
        for c,ct in cnt.items():
            if c=='X': continue
            v,f=ct.most_common(1)[0]
            if v=='' : continue
            if f==1 and sum(ct.values())>2: continue
            new[c]=v
        key=new
    return key,cnt,tot
