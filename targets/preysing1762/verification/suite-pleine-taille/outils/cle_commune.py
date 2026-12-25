# usage : cle_commune.py D1 D2 n1 n2 lignes.txt [key-mesure.tsv] > cle ; places ou les deux partages donnent la meme valeur et ou n1 et n2 lisent pareil sans « ? »
# avec key-mesure.tsv : ses effectifs s'ajoutent. Grade : A si 2 places au moins et 2/3, sinon B. Detail des places sur stderr.
import sys,os,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
from collections import Counter,defaultdict
def lit(f):
    return {r:[x.split('=',1) for x in t.split() if '=' in x] for r,t in lignes(f)}
a,b=lit(sys.argv[1]),lit(sys.argv[2]); L=open(sys.argv[5]).read().split()
nv=lambda g:'_' if g=='_' else '?' if '?' in g or not g else norm(g)
V=defaultdict(Counter); tot=ok=ne=0
if len(sys.argv)>6:
    for l in list(open(sys.argv[6],encoding='utf-8'))[1:]:
        n,v,g,c,o=(l.rstrip('\n').split('\t')+[''])[:5]; o=[x.strip().rsplit(':',1) for x in o.split(',') if ':' in x]
        for k,x in o: V[n][k]+=int(x)
        V[n][v]+=int(c)-sum(int(x) for _,x in o)
for r in L:
    if [x[0] for x in a.get(r,[])]!=[x[0] for x in b.get(r,[])]: print('# ECART',r,file=sys.stderr);continue
    for (n,x),(_,y) in zip(a[r],b[r]):
        tot+=1; x,y=nv(x),nv(y)
        if not n.isdigit(): ne+=1;continue
        if x==y!='?': V[n][x]+=1; ok+=1
print('nombre\tvaleur\tgrade\tplaces\tautres')
for n in sorted(V,key=int):
    c=sorted(V[n].items(),key=lambda t:(-t[1],t[0])); t=sum(V[n].values())
    print(n,c[0][0],'A' if c[0][1]>=2 and c[0][1]*3>=t*2 else 'B',t,', '.join(f'{k}:{x}' for k,x in c[1:]),sep='\t')
print(f'# {tot} places, {ok} communes, {ne} nombres douteux ecartes',file=sys.stderr)
