# build_paris.py — table nombre -> mot, lignes d'entraînement seulement (règles de PROTOCOLE-PARIS.md § 4)
import json,math
from collections import defaultdict
B='/Users/bdudout/Documents/cypher/dechiffrements-europe/bl-add61574-1717/paris/'
D=json.load(open(B+'data-paris.json')); held=set(D['held']); L=D['L']
def key(i):
    f,p,l=i.split('-');return f,int(p[1:]),int(l[1:])
train=[i for i in L if i not in held]
bypos={key(i):i for i in train}
def window(i):
    f,p,l=key(i);ws=set(L[i]['words'])
    for d in (-1,1):
        j=bypos.get((f,p,l+d))
        if j: ws|=set(L[j]['words'])
    return ws
W={i:window(i) for i in train}
base=defaultdict(int)
for i in train:
    for w in W[i]: base[w]+=1
N=len(train)
lv=defaultdict(set)
for i in train:
    for n in set(L[i]['nums']): lv[n].add(i)
def tail(n,k,b): return sum(math.comb(n,j)*b**j*(1-b)**(n-j) for j in range(k,n+1))
table={}
for v,ls in lv.items():
    n=len(ls)
    if n<3: continue
    cnt=defaultdict(int)
    for i in ls:
        for w in W[i]: cnt[w]+=1
    best=None
    for w,k in cnt.items():
        if k/n<0.80: continue
        p=tail(n,k,base[w]/N)
        if p<=0.001 and (best is None or (p,w)<best[:2]): best=(p,w,k,n)
    if best: table[v]=best
with open(B+'table-paris.tsv','w') as f:
    f.write('valeur\tmot\tk\tn_lignes\tp\tfiches_ou_provenance\n')
    for v,(p,w,k,n) in sorted(table.items(),key=lambda x:int(x[0])):
        prov=sorted(i for i in lv[v] if w in W[i])
        f.write(f'{v}\t{w}\t{k}\t{n}\t{p:.2e}\t{";".join(prov)}\n')
sure=sum(1 for v,(p,w,k,n) in table.items() if n>=5 and k/n>=0.9)
print('train',N,'valeurs>=3 lignes',sum(1 for ls in lv.values() if len(ls)>=3),'table',len(table),'dont sures (n>=5 et accord>=0.9)',sure,'probables',len(table)-sure)
