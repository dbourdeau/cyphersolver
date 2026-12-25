import sys,math,json,collections
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base import *
def prior(c,s,aligned,nw):
    l=len(s)
    if c=='S':
        return {0:0.005,1:0.95/24,2:0.02/300}.get(l,1e-12)
    if l==0: return 1e-9
    if nw>4: return 1e-12
    if not aligned: return (1e-6 if l<=6 else 1e-12)
    return 1e-3*(0.02**(nw-1))
def dp(tk,words,cnt,tot,ALPHA=1.0,SKIPW=9.0,SKIPT=9.0,band=900,free_end=False):
    chars=''.join(words); starts=set(); p=0
    for w in words: starts.add(p); p+=len(w)
    starts.add(p); m=len(chars); n=len(tk)
    INF=1e18; best=[[INF]*(m+1) for _ in range(n+1)]; bp=[[None]*(m+1) for _ in range(n+1)]
    nxt={}; p=0
    for w in words: nxt[p]=p+len(w); p+=len(w)
    best[0][0]=0
    for i in range(n+1):
        c0=int(i*m/max(n,1)); lo=max(0,c0-band); hi=min(m,c0+band)
        row=best[i]
        for j in range(lo,hi+1):
            b=row[j]
            if b>=INF: continue
            if j in nxt:  # skip clear word
                k=nxt[j]; v=b+SKIPW+0.3*(k-j)
                if v<row[k]: row[k]=v; bp[i][k]=('w',i,j)
            if i==n: continue
            g=tk[i]; c=cls(g); L=2 if c=='S' else 40
            v=b+SKIPT
            if v<best[i+1][j]: best[i+1][j]=v; bp[i+1][j]=('t',i,j,'')
            nw=0
            for l in range(0,min(L,m-j)+1):
                s=chars[j:j+l]
                if l>0 and (j+l) in starts: nw+=1
                al=(j in starts) and ((j+l) in starts)
                cc=cnt.get(g,{}); P=(cc.get(s,0)+ALPHA*prior(c,s,al,max(nw,1)))/(tot.get(g,0)+ALPHA)
                v=b-math.log(P)
                if v<best[i+1][j+l]: best[i+1][j+l]=v; bp[i+1][j+l]=('e',i,j,s)
    # backtrace
    i,j=n,m; path=[]
    if free_end:
        i=min(range(n+1),key=lambda k: best[k][m]+0.5*(n-k))
    while (i,j)!=(0,0):
        x=bp[i][j]
        if x is None: return None,INF
        if x[0]=='w': path.append(('skipw',chars[x[2]:j])); i,j=x[1],x[2]
        elif x[0]=='t': path.append((tk[x[1]],None)); i,j=x[1],x[2]
        else: path.append((tk[x[1]],x[3])); i,j=x[1],x[2]
    return path[::-1],best[n][m] if not free_end else best[i][m]
def train(pairs,iters=8,seed=None,SW=3,init=None):
    cnt={g:{v:SW} for g,v in (seed or {}).items()}; tot={g:SW for g in (seed or {})}
    if init: cnt={g:dict(c) for g,c in init.items()}; tot={g:sum(c.values()) for g,c in cnt.items()}
    for it in range(iters):
        nc=collections.defaultdict(collections.Counter); res=[]; T=0
        for pr in pairs:
            tk,words=pr[0],pr[1]; fe=len(pr)>2 and pr[2]
            path,cost=dp(tk,words,cnt,tot,free_end=fe); T+=cost; res.append(path)
            for g,s in path:
                if g!='skipw' and s is not None: nc[g][s]+=1
        for g,v in (seed or {}).items(): nc[g][v]+=SW if it<3 else 0
        cnt={g:dict(c) for g,c in nc.items()}; tot={g:sum(c.values()) for g,c in nc.items()}
        print('iter',it,round(T),file=sys.stderr)
    return cnt,res
