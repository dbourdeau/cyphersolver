# valeurs donnees au meme rang par les deux decoupes. nombre sans '?' ni '/', sans '~' = lu pareil par les deux copies, '~' = une copie doutait
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
from collections import defaultdict,Counter
K={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open('mesure/cle-mesure2.tsv') if l[0].isdigit()}
def lit(f):
    d={}
    for r,t in lignes(f): d[r]=[x.split('=',1) for x in t.split() if '=' in x]
    return d
a,b=lit('copies/D1-decoupe.txt'),lit('copies/D2-decoupe.txt')
nv=lambda g:'_' if g=='_' else '?' if '?' in g or not g else norm(g)
V=defaultdict(list); c=Counter()
for r in a:
    if len(a[r])!=len(b.get(r,[])): print('# rangs differents',r,len(a[r]),len(b.get(r,[])));continue
    for i,((n,x),(m,y)) in enumerate(zip(a[r],b[r])):
        q=n.rstrip('~')
        if not q.isdigit(): continue
        x,y=nv(x),nv(y); V[q].append((r,x,y,'~' in n))
print('nombre\tvaleur_commune\tplaces_communes\tplaces_total\tlu_sans_doute\tcle_publiee\tlieux')
for q in sorted(V,key=int):
    L=V[q]; ok=[t for t in L if t[1]==t[2]!='?']
    if not ok: 
        c['sans accord']+=1; continue
    v,k=Counter(t[1] for t in ok).most_common(1)[0]
    net=sum(1 for t in ok if t[1]==v and not t[3]); kp=K.get(q)
    if kp and kp[1]==v: c['cle confirmee '+kp[2]]+=1; continue
    print(q,v,k,len(L),net,(kp[2]+':'+kp[1]) if kp else '-',' '.join(f'{t[0]}={t[1]}/{t[2]}' for t in L),sep='\t'); c['cle differente' if kp else 'nouveau']+=1
print('#',dict(c))
