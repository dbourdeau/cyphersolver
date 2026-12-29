import sys
from show2 import *
B=load();out=[]
for k,d in sorted(B.items()):
    c=clusters(list(d.values()))
    for n,g in enumerate(c):
        if n==0 and len(g)>2 and k not in('petr1',):continue
        m=sorted(g,key=lambda x:-x['score'])
        if m[0]['score']<74:continue
        out.append((k,n,len(g),m))
for k,n,s,m in out:
    for x in m[:2 if s<6 else 1]:
        d,ls,i,j=best(x)
        a=' / '.join(ls[max(0,i-4):i]);b=' / '.join(ls[i:j]);e=' / '.join(ls[j:j+4])
        print(f"== {k} cl{n} size{s} {x['score']} | {x['ms'].replace('Bibliothèque nationale de France, Département des manuscrits','BnF')} | {d.get('notBefore')} | {x['part']} {i}/{len(ls)} | {str(d.get('scopecontent') or '')[:120]}\n{a} >>> {b} <<< {e}")
