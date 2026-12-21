# Are used groups clustered along one digit-pair axis? (ordered code => neighbouring lines of the same page are related words)
from corp import *
import random, numpy as np
random.seed(3)
def stats(types):
    S=set(types)
    res={}
    for d in (1,2,3):
        a=sum(1 for g in S if ('%04d'%(int(g[:2])*100+(int(g[2:])+d)%100)) in S)   # same first2, last2 +d
        b=sum(1 for g in S if ('%02d%s'%((int(g[:2])+d)%100,g[2:])) in S)           # same last2, first2 +d
        c=sum(1 for g in S if ('%04d'%((int(g)+d)%10000)) in S)                     # plain numeric +d
        res[d]=(a,b,c)
    return res
def control(n,reps=300):
    out={d:[] for d in (1,2,3)}
    for _ in range(reps):
        S=['%04d'%x for x in random.sample(range(10000),n)]
        r=stats(S)
        for d in r: out[d].append(r[d][0])
    return {d:(np.mean(v),np.std(v)) for d,v in out.items()}
for h in ('H1','H2'):
    c=counter(h)
    for name,ty in (('all types',list(c)),('types seen>=2',[g for g in c if c[g]>=2])):
        r=stats(ty); ctl=control(len(ty))
        print(h,name,len(ty))
        for d in r:
            m,s=ctl[d]
            print('   lag %d: last2-axis %d (z=%.1f)  first2-axis %d (z=%.1f)  numeric %d   chance %.1f±%.1f'%(d,r[d][0],(r[d][0]-m)/s,r[d][1],(r[d][1]-m)/s,r[d][2],m,s))
