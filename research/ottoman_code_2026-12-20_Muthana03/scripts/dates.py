# The reference formula  H1: 9261 X 2239   H2: 6114 X 6890   ("du X courant"?)
# Test: if X is a day of the month, telegrams sharing the same X should be dated on similar days of the month,
# and X is bounded above by the day of the telegram.
from corp import *
import random, numpy as np
random.seed(7)
def slot(h,post):
    out=[]
    for k,gs in H[h].items():
        if not T[k]['date'] or T[k]['date']=='None': continue
        d=int(T[k]['date'][8:])
        for i in range(1,min(len(gs),14)):
            if gs[i]==post: out.append((gs[i-1],d,k,T[k]['date']))
    return out
def test(pairs,label):
    by=collections.defaultdict(list)
    for x,d,k,dt in pairs: by[x].append(d)
    rep={x:v for x,v in by.items() if len(v)>=2}
    def stat(by_):
        return sum(sum(abs(a-b) for i,a in enumerate(v) for b in v[i+1:]) for v in by_.values() if len(v)>=2)
    obs=stat(by); ds=[d for _,d,_,_ in pairs]; xs=[x for x,_,_,_ in pairs]
    cnt=0;N=20000;vals=[]
    for _ in range(N):
        random.shuffle(ds); b=collections.defaultdict(list)
        for x,d in zip(xs,ds): b[x].append(d)
        s=stat(b); vals.append(s); cnt+=(s<=obs)
    print(label,': %d formula instances, %d distinct X, %d X used more than once'%(len(pairs),len(by),len(rep)))
    print('   sum of |day differences| between telegrams sharing X: observed %d ; permutation mean %.1f ; p = %.4f'%(obs,np.mean(vals),cnt/N))
    for x,v in sorted(by.items(),key=lambda kv:min(kv[1])): print('   %s  telegram days %s  ->  X <= %d'%(x,sorted(v),min(v)))
p1=slot('H1','2239'); test(p1,'H1  X 2239')
p2=slot('H2','6890'); test(p2,'H2  X 6890')
