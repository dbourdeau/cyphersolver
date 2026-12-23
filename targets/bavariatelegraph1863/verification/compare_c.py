import json
from mesure import *
V=json.load(open('v602.json'));g=T['1705_v546']['g'].split();g2=V['g2'].split()
def lab(k,g,c):
    a,b=score(g,tab,n(c));w=wit(g,n(c));print(k,'%d/%d'%(a,b),'temoins max %.2f moy %.2f, >=score: %d/200'%(max(w),sum(w)/200,sum(x>=a/b for x in w)))
print('v546 contre:');lab('v602 par1',g,V['par1']);lab('v602 par2',g,V['par2'])
for k,p in T.items():
    if 'clair' in p:lab(k,g,p['clair'])
print('v602 chiffre contre par2:');lab('g2/par2',g2,V['par2']);lab('g2/par1',g2,V['par1'])
print('groupes communs v546/v602:',[x for x in g if x in g2])
assert len(g)==len(V['seg546'])==19 and len(g2)==len(V['seg2'])==20
a=dict(zip(g,V['seg546']));b=list(zip(g2,V['seg2']))
print('valeurs communes:',[(x,a[x],y) for x,y in b if x in a])
print('table gelee vs seg par1:',[(x,tab[x],a[x]) for x in g if x in tab]);print('table gelee vs seg par2:',[(x,tab[x],y) for x,y in b if x in tab])
