"""Iberti 1595: one number per letter against the gloss; how far do the recurrences agree?  Post hoc, not a held-out test."""
import random,collections
a='1827431133244120152436322622'; b='12561715272443262531243332382212691624311112362710'
n=[s[i:i+2] for s in (a,b) for i in range(0,len(s),2)]
g=['al','acomodamento',['con'],['Savoia'],['et'],'al','matrimonio',['del (or con)'],['Sr'],['Don'],'micheli']
P=[]; i=0
for x in g:
    for l in (x if isinstance(x,str) else [x[0]]): P.append((n[i],l,isinstance(x,str))); i+=1
assert i==len(n)
L=[(p,l) for p,l,k in P if k]
def agree(L):
    d=collections.defaultdict(collections.Counter)
    for p,l in L: d[p][l]+=1
    rep=[c for c in d.values() if sum(c.values())>1]
    return sum(max(c.values())-1 for c in rep), sum(sum(c.values())-1 for c in rep), len(d)
r=agree(L); R=random.Random(2312); T=[]
for _ in range(10000):
    q=[l for _,l in L]; R.shuffle(q); T.append(agree([(p,l) for (p,_),l in zip(L,q)])[0])
print('numbers',len(n),'letters',len(L),'distinct',r[2],'| repeats that agree',r[0],'of',r[1])
print('10000 shuffles of the letters: best',max(T),'mean',sum(T)/len(T))
d=collections.defaultdict(list)
for p,l in L: d[l].append(p)
for l in sorted(d): print(l,' '.join(f'{k}x{v}' for k,v in collections.Counter(d[l]).items()))
print([ (p,l) for p,l,k in P if not k])
