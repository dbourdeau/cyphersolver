# How far does the German effect rest on the pair DE? Pair D-E scored 0 in both bells and controls; also DE as one founder's block (one token in shuffles)
import random,sys,collections
sys.path.insert(0,'py'); from bells2 import DI,LI,T,sc,shuf,lo
random.seed(11); N=2000; L=lo({**DI,**LI},{})
c=collections.Counter(v[i:i+2] for v in L for i in range(len(v)-1)); print(c.most_common(12))
S=[shuf(L) for _ in range(N)]; o=sum(v.count('de') for v in L); print('DE count',o,'control mean %.2f'%(sum(v.count('de') for s in S for v in s)/N),'p=%.4f'%(sum(sum(v.count('de') for v in s)>=o for s in S)/N))
def shb(L):
    r=[]
    for v in L: q=list(v.replace('de','#')); random.shuffle(q); r.append(''.join(q).replace('#','de'))
    return r
S2=[shb(L) for _ in range(N)]
for tn in T:
    g=dict(T[tn]); g[('d','e')]=0.0
    x=sc(L,g,0); print(tn,'without DE p=%.3f'%(sum(sc(s,g,0)>=x for s in S)/N))
    g=T[tn]; x=sc(L,g,0); print(tn,'DE kept as a block in the control p=%.3f'%(sum(sc(s,g,0)>=x for s in S2)/N))
