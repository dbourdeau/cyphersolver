import sys,random; sys.argv=['x','1']
exec(open('py/sol.py',encoding='utf8').read().split("if __name__")[0])
rng=random.Random(3); out=[]
from collections import Counter
C=Counter(SC); com=[a for a,b in C.most_common(14)]
import itertools
opts=[(a,) for a in com]+list(itertools.combinations(com[:7],2))
for o in opts:
    s=[a for a in SC if a not in o]; r=solve(s,rng,8,7000); out.append((r[0],o,len(s),r[1])); print('%.2f'%r[0],o,len(s),r[1],flush=True)
out.sort(reverse=True); print('BEST',out[:6])
i=5000
for L in (100,90,80):
    for z in range(3):
        i+=777; r=solve(list(te[i:i+L]),rng,8,7000); print('control',L,'%.2f'%r[0], sum(a==b for a,b in zip(te[i:i+L],r[1]))/L)
