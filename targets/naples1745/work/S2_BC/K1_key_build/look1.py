import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
from collections import Counter
W=[w for r in TRAIN for w in words_of(r)]
g=Counter(x for w in W for x in w)
ini=Counter(w[0] for w in W); fin=Counter(w[-1] for w in W); alone=Counter(w[0] for w in W if len(w)==1)
print('group  n  init fin alone | top next | top prev')
nx={};pv={}
for w in W:
    for a,b in zip(w,w[1:]): nx.setdefault(a,Counter())[b]+=1; pv.setdefault(b,Counter())[a]+=1
for k,v in g.most_common(90):
    print(k,v,ini[k],fin[k],alone[k],'|',' '.join('%s:%d'%x for x in nx.get(k,Counter()).most_common(6)),'|',' '.join('%s:%d'%x for x in pv.get(k,Counter()).most_common(6)))
# doubled groups
print('doubles',Counter(a for w in W for a,b in zip(w,w[1:]) if a==b).most_common(20))
# Sukhotin
top=[k for k,_ in g.most_common(40) if '!' not in k]
M={a:{b:0 for b in top} for a in top}
for w in W:
    for a,b in zip(w,w[1:]):
        if a in M and b in M and a!=b: M[a][b]+=1; M[b][a]+=1
s={a:sum(M[a].values()) for a in top}; vow=[]
while True:
    c=max((x for x in top if x not in vow),key=lambda x:s[x])
    if s[c]<=0: break
    vow.append(c)
    for x in top:
        if x not in vow: s[x]-=2*M[x][c]
print('sukhotin vowels',vow)
