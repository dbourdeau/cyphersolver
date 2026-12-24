# usage : lecture.py cle-toutes-pages.tsv deduites.tsv minute.txt pages copies... ; rend la lecture, compte, controle la suite des nombres
import sys,re
from collections import Counter
K={}
for l in open(sys.argv[1]):
    r=l.rstrip('\n').split('\t')
    if r[0].isdigit(): K[r[0]]=(r[1],r[2])
for l in open(sys.argv[2]):
    n,v=l.rstrip('\n').split('\t'); K[n]=(v,'C')
K['199']=('donne','B'); K['290']=('gr','C')
for n in list(K):
    if int(n)>=723 and n not in('734',): del K[n]
c=Counter(); g=Counter(); seq=[]
def f(m):
    q=m.group(1); h=q[0]=='?'; e=q[0]=='!'; G=q.lstrip('?!').split('.'); seq.extend(G)
    if h: c['trou']+=1; g['trou']+=len(G); return '‹'+q[1:]+'›'
    if len(G)==1 and int(G[0])>=723: c['nom']+=1; g['nom']+=1; return '#'+G[0]
    z=[K.get(x) or print('MANQUE',x) or ('?','C') for x in G]; w=''.join(v for v,_ in z)
    s='C' if e or any(d=='C' for _,d in z) else 'S'; c[s]+=1
    for _,d in z: g['C' if d=='C' else 'S']+=1
    return w if s=='S' else '{'+w+'}'
t=open(sys.argv[3]).read()
o='\n'.join(l if l.startswith('# ') else re.sub(r'\[([?!]?\d[\d.]*)\]',f,l) for l in t.split('\n'))
print(o); n=c['S']+c['C']+c['trou']
print(f"\n## mots chiffres {n} : surs {c['S']} ({c['S']/n:.3f}), probables {c['C']}, trous {c['trou']} ; noms de code a part {c['nom']}\n## groupes {sum(g.values())} : {dict(g)}")
open(sys.argv[4],'w').write(' '.join(seq))
