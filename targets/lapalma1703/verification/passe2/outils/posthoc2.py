# APRES la mesure : d'ou viennent les ecarts. Ne change pas le resultat.
import sys,re;sys.path.insert(0,'outils')
import mesure2 as q
from collections import Counter
K,Nb=q.cle('lecteurs/y3/copie_y3.tsv'); r=q.refB(); B=q.lire('lecteurs/y3/copie_y3.tsv','B')
W=[w for k in sorted(B) for w in q.m.chif(B[k])]
f2=re.compile(r'^(g[vq][s5]|plt|%3[d8]?(ez?)?|%38ez)$')
W2=[w for w in W if not f2.match(w)]; print('formule en gv5/%38ez otee aussi :',round(q.accord(q.dec(W2,K),r),4), 'mots otes', len(W)-len(W2), 'dont hors regle gelee', [w for w in W if f2.match(w) and not q.FORM.match(w)])
d=q.dec(W2,K); al=q.m.dp(list(d),list(r),lambda x,y:1 if x==y else -1,-1.0)
seg=[];cur=['','']
for x,y in al:
    if x==y:
        if cur!=['','']: seg.append(tuple(cur));cur=['','']
    else: cur[0]+=x or '';cur[1]+=y or ''
print('ecarts (nous, Zelande):',len(seg));print(seg)
for x in sorted(Nb): print(x,K[x],dict(Nb[x].most_common(4)))
