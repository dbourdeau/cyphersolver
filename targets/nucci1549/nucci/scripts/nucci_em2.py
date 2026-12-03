"""Pair-HMM hard EM: each plain letter emits 1 or 2 figures; gaps allowed on both sides. Claude Opus 5.5, 28 Nov 2026."""
import sys,re,math,collections,random
sys.path.insert(0,__file__.rsplit('/',1)[0]); import nucci_lib as N
GP,GC,UNK=5.0,5.0,9.0
def align(P,C,E,band=140):
    n,m=len(P),len(C); INF=1e18; r=m/max(n,1)
    D=[[INF]*(m+1) for _ in range(n+1)]; B=[[0]*(m+1) for _ in range(n+1)]; D[0][0]=0
    for i in range(n+1):
        lo=max(0,int(i*r)-band); hi=min(m,int(i*r)+band)
        Di=D[i]; Bi=B[i]
        for j in range(lo,hi+1):
            if i==0 and j==0: continue
            best=INF;b=0
            if i>0:
                p=P[i-1]; Dp=D[i-1]
                if j>0:
                    v=Dp[j-1]+E.get((p,C[j-1]),UNK)
                    if v<best: best=v;b=1
                if j>1:
                    v=Dp[j-2]+E.get((p,C[j-2:j]),UNK)
                    if v<best: best=v;b=2
                v=Dp[j]+GP
                if v<best: best=v;b=3
            if j>0:
                v=Di[j-1]+GC
                if v<best: best=v;b=4
            Di[j]=best;Bi[j]=b
    i,j=n,m;out=[]
    while i>0 or j>0:
        b=B[i][j]
        if b==1: out.append((P[i-1],C[j-1]));i-=1;j-=1
        elif b==2: out.append((P[i-1],C[j-2:j]));i-=1;j-=2
        elif b==3: out.append((P[i-1],None));i-=1
        else: out.append((None,C[j-1]));j-=1
    return D[n][m],out[::-1]
def estimate(pairs):
    c=collections.Counter((p,t) for p,t in pairs if p and t); tot=collections.Counter()
    for (p,t),v in c.items(): tot[p]+=v
    return {(p,t):-math.log((v+0.2)/(tot[p]+5))+0.5*len(t) for (p,t),v in c.items()},c
def run(P,C,E,iters=8):
    for k in range(iters):
        s,pairs=align(P,C,E); E,c=estimate(pairs)
    return s,pairs,E,c
def report(c):
    bt=collections.defaultdict(collections.Counter)
    for (p,t),v in c.items(): bt[t][p]+=v
    return bt
if __name__=='__main__':
    P=N.slip(sys.argv[1]); C=N.cipher(sys.argv[2]).replace('?','')
    seeds=dict(x.split('=') for x in sys.argv[3:])
    E={(p,t):1.0 for t,p in seeds.items()}
    s,pairs,E,c=run(P,C,E)
    print('cost',round(s))
    bt=report(c)
    for t in sorted(bt,key=lambda t:-sum(bt[t].values())):
        print(t,sum(bt[t].values()),bt[t].most_common(3))
    print(' '.join(f'{t or "_"}={p or "_"}' for p,t in pairs[:150]))
