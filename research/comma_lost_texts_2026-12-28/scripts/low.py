import sys
from show2 import *
B=load();n=0
for k,d in sorted(B.items()):
    for q,g in enumerate(clusters(list(d.values()))):
        if (q==0 and len(g)>2 and k!='petr1') or max(x['score'] for x in g)>=74:continue
        for x in g:
            n+=1
            if k in('petr1','enn1') and n%6:continue
            d2,ls,i,j=best(x);print(f"== {k} size{len(g)} {x['score']} | {x['ms'][-40:]} | {d2.get('notBefore')} | {' / '.join(ls[max(0,i-1):j+1])[:330]}")
print('low total',n)
