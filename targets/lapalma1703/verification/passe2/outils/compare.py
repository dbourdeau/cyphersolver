import sys,re;sys.path.insert(0,'outils')
import mesure2 as q
from collections import Counter
a,b=(q.m.rd(f'lecteurs/{x}/copie_{x}.tsv') for x in ('y1','y2'))
assert list(a)==list(b) and len(a)==142, (len(a),len(b),set(a)^set(b))
c=Counter();tot=Counter();o=open('lecteurs/y3/deux_copies.txt','x');nl=0
for k in a:
    u,v=(''.join(q.m.chif(x)) for x in (a[k],b[k])); al=q.m.dp(list(u),list(v),lambda x,y:1 if x==y else -1,-1.0)
    for x,y in al:
        tot[k[0]]+=1; 
        if x!=y: c[tuple(sorted((x or '-',y or '-')))]+=1; tot[k[0]+'d']+=1
    if a[k]!=b[k]: nl+=1; o.write(f'{k}\n  1: {a[k]}\n  2: {b[k]}\n')
    else: o.write(f'{k}\n  1=2: {a[k]}\n')
print({l:round(1-tot[l+'d']/tot[l],4) for l in 'ABC'},'total',round(1-sum(tot[l+'d'] for l in 'ABC')/sum(tot[l] for l in 'ABC'),4),dict(tot),'lignes differentes',nl)
print(c.most_common(30))
