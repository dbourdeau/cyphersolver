"""Sous-test, balayage de paramètres, L1-L12 seulement. Mesure poolée sur les 4 plis CV."""
import sys, os, itertools, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align_lib as a
ALL = a.load_lines(range(1, 13)); assert max(ALL) == 12
folds = [[1,2,3],[4,5,6],[7,8,9],[10,11,12]]
def pooled(alpha, beta, nseeds, sweeps, minsup):
    G=P=C=NJ=0; W=[[0,0] for _ in range(100)]
    for f in folds:
        tr={i:ALL[i] for i in ALL if i not in f}; te={i:ALL[i] for i in f}
        sc,sd,m=a.best_fit(tr,alpha,beta,range(1,nseeds+1),sweeps)
        lex={n:v[0] for n,v in m.lexicon(minsup).items()}
        g,p,c,nj=a.evaluate(lex,te); G+=g;P+=p;C+=c;NJ+=nj
        for w in range(100):
            gw,pw,_,_=a.evaluate(lex,te,perm=a.permuted_lexicon(lex,w+1)); W[w][0]+=gw; W[w][1]+=pw
    ws=[x/y for x,y in W if y]
    return G/P, C, NJ, max(ws), statistics.mean(ws)
for alpha,beta,sweeps,nseeds in itertools.product([0.05,0.2,0.5],[0.5,2,8],[25],[20]):
    M,C,NJ,mx,mn=pooled(alpha,beta,nseeds,sweeps,1)
    print("a=%.2f b=%.1f seeds=%d  M=%.3f cov=%d/%d permMax=%.3f permMean=%.3f margin=%.3f"%(alpha,beta,nseeds,M,C,NJ,mx,mn,M-mx)); sys.stdout.flush()
