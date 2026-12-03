"""Hard-EM alignment of a Nucci cipher page (tokenised: 8 + figure is a pair, any other figure alone) to its slip.
Claude Opus 5.5, 28 Nov 2026."""
import sys,re,math,collections,random
sys.path.insert(0,__file__.rsplit('/',1)[0]); import nucci_lib as N
def toks(c): return re.findall('8.|[^8]',c)
def align(P,T,E,gapP=6.0,gapT=6.0):
    n,m=len(P),len(T); INF=1e18
    D=[[INF]*(m+1) for _ in range(n+1)]; B=[[0]*(m+1) for _ in range(n+1)]
    D[0][0]=0
    for i in range(n+1):
        Di=D[i]
        for j in range(m+1):
            if i==0 and j==0: continue
            best=INF;b=0
            if i>0 and j>0:
                v=D[i-1][j-1]+E.get((P[i-1],T[j-1]),12.0)
                if v<best: best=v;b=1
            if i>0:
                v=D[i-1][j]+gapP
                if v<best: best=v;b=2
            if j>0:
                v=Di[j-1]+gapT
                if v<best: best=v;b=3
            Di[j]=best;B[i][j]=b
    i,j=n,m;pairs=[]
    while i>0 or j>0:
        b=B[i][j]
        if b==1: pairs.append((P[i-1],T[j-1],i-1,j-1));i-=1;j-=1
        elif b==2: pairs.append((P[i-1],None,i-1,None));i-=1
        else: pairs.append((None,T[j-1],None,j-1));j-=1
    return D[n][m],pairs[::-1]
def estimate(pairs):
    c=collections.Counter((p,t) for p,t,_,_ in pairs if p and t); tot=collections.Counter()
    for (p,t),v in c.items(): tot[t]+=v
    E={}
    for (p,t),v in c.items(): E[(p,t)]=-math.log((v+0.1)/(tot[t]+2))
    return E,c
def run(P,T,init,iters=8):
    E=init
    for k in range(iters):
        s,pairs=align(P,T,E); E,c=estimate(pairs)
    return s,pairs,E,c
if __name__=='__main__':
    P=N.slip(sys.argv[1]); T=toks(N.cipher(sys.argv[2]))
    # init: rank-frequency matching
    pf=[a for a,_ in collections.Counter(P).most_common()]; tf=[a for a,_ in collections.Counter(T).most_common()]
    E={(pf[k],tf[k]):1.0 for k in range(min(len(pf),len(tf)))}
    s,pairs,E,c=run(P,T,E)
    print('cost',s)
    bt=collections.defaultdict(collections.Counter)
    for (p,t),v in c.items(): bt[t][p]+=v
    for t in sorted(bt): print(t, bt[t].most_common(4))
