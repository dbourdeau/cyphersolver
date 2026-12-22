"""Sous-test L1-L11 seulement (aucune ligne L12-L14 chargée), hyperparamètres 1J1300 FIXES (pas de balayage)."""
import sys, os, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align_lib as a
ALL = a.load_lines(range(1, 12)); assert max(ALL) == 11
folds = [[1,2,3],[4,5,6],[7,8,9],[10,11]]
G=P=C=NJ=0; W=[[0,0] for _ in range(100)]
for f in folds:
    tr={i:ALL[i] for i in ALL if i not in f}; te={i:ALL[i] for i in f}
    sc,sd,m=a.best_fit(tr,0.2,2.0,range(1,21),25)
    lex={n:v[0] for n,v in m.lexicon(1).items()}
    g,p,c,nj=a.evaluate(lex,te); G+=g;P+=p;C+=c;NJ+=nj
    print("pli",f,"M=%s couverts %d/%d"%(("%.3f"%(g/p)) if p else "-",c,nj))
    for w in range(100):
        gw,pw,_,_=a.evaluate(lex,te,perm=a.permuted_lexicon(lex,w+1)); W[w][0]+=gw; W[w][1]+=pw
ws=[x/y for x,y in W if y]
print("M poole=%.3f (%d/%d) couverts %d/%d C=%.2f ; temoins permutes max=%.3f moy=%.3f marge=%.3f"%(G/P,G,P,C,NJ,C/NJ,max(ws),statistics.mean(ws),G/P-max(ws)))
