# EXPLORATORY, written after the primary test: longest alphabetical chain when each label may use any word a blind reader gave
import json,random,bisect
exec(open('test.py').read().split("A=[(r[0]")[0])
R=[{r[0]:r for r in rd(f'reader{i}.tsv')} for i in (1,2,3)]
def opts(l): return sorted({norm(w) for x in R for w in (x[l][1],x[l][2])})
O={l:opts(l) for l in inv}
def chain(order):
    # tails: patience with option sets (choose at most one per label): process options descending
    T=[]
    for l in order:
        for w in reversed(O[l]):
            i=bisect.bisect_left(T,w)
            if i==len(T): T.append(w)
            else: T[i]=w
    return len(T)
order=sorted(inv,key=lambda l:inv[l]); real=chain(order)
r=random.Random(2); c=[]
for _ in range(20000):
    o=order[:]; r.shuffle(o); c.append(chain(o))
print('labels',len(order),'chain',real,'controls mean %.1f max %d, >=real %d/20000'%(sum(c)/len(c),max(c),sum(x>=real for x in c)))
# recover one longest chain
best=[]
import functools
items=[(l,w) for l in order for w in O[l]]
pos={l:i for i,l in enumerate(order)}
L={}
for l,w in items:
    b=(0,None)
    for (l2,w2),v in L.items():
        if pos[l2]<pos[l] and w2<w and v[0]>b[0]: b=(v[0],(l2,w2))
    L[(l,w)]=(b[0]+1,b[1])
k=max(L,key=lambda k:L[k][0]); out=[]
while k: out.append(k); k=L[k][1]
print(' '.join(f'{inv[l]}:{w}' for l,w in out[::-1]))
