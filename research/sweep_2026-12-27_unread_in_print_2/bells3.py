# Skeleton test: longest common subsequence of each bell (best starting point round the bell) with bell texts; control = shuffled bells
import random,sys
sys.path.insert(0,'py'); from bells2 import DI,LI,shuf
X={'Ave Maria':'auemariagratiaplenadominustecumbenedictatuinmulieribusetbenedictusfructusuentristui','O rex glorie':'orexglorieueniucumpace'.replace('ueniucum','uenicum'),
'Magi':'casparmelchiorbalthasar','Evangelists':'lucasmarcusmatheusiohannes','Names Jesus':'ihesusnazarenusrexiudeorum'}
def lcs(a,b):
    p=[0]*(len(b)+1)
    for c in a:
        q=[0]
        for j,d in enumerate(b): q.append(p[j]+1 if c==d else max(p[j+1],q[j]))
        p=q
    return p[-1]
def best(v,t): return max(lcs((v[i:]+v[:i]),t) for i in range(len(v)))
random.seed(7); N=200
B={k:v.lower().replace('v','u').replace('.','') for k,v in {**DI,**LI}.items()}
for tn,t in X.items():
  for d,tt in (('fwd',t),('back',t[::-1])):
    o={k:best(v,tt) for k,v in B.items()}; tot=sum(o.values()); C={k:[best(shuf([v])[0],tt) for _ in range(N)] for k,v in B.items()}
    S=[sum(C[k][i] for k in B) for i in range(N)]; ind={k:sum(x>=o[k] for x in C[k])/N for k in B}
    print(tn,d,'sum',tot,'control %.1f'%(sum(S)/N),'p=%.3f'%(sum(x>=tot for x in S)/N),'| single bells p<0.05:',{k:(o[k],ind[k]) for k in B if ind[k]<.05},flush=True)
