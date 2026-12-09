import json,math,random,itertools,sys
from ctc import *
lm=json.load(open('../sunyatsen/lm_zh.json',encoding='utf8'))
uni=lm['uni']; bi=lm['bi']; tot=sum(uni.values()); bt=sum(bi.values())
def score(s):
    sc=0
    for i,c in enumerate(s):
        u=uni.get(c,0)
        if u==0: sc-=15; continue
        sc+=math.log(u/tot)
        if i and s[i-1:i+1] in bi: sc+=3.0
    return sc
g=groups(); body=[x for x in g[10:] if '?' not in x]
def dec(key,perm):
    return ''.join(ch(''.join(key[j][int(x[perm[j]])] for j in range(4))) for x in body)
best=None
for perm in itertools.permutations(range(4)):
  for rs in range(4):
    key=[ [str(d) for d in random.sample(range(10),10)] for _ in range(4)]
    cur=score(dec(key,perm))
    T=5.0
    for it in range(20000):
        j=random.randrange(4); a,b=random.sample(range(10),2)
        key[j][a],key[j][b]=key[j][b],key[j][a]
        s=score(dec(key,perm))
        if s>cur or random.random()<math.exp((s-cur)/T): cur=s
        else: key[j][a],key[j][b]=key[j][b],key[j][a]
        T=max(0.2,T*0.9997)
    if best is None or cur>best[0]: best=(cur,perm,[''.join(k) for k in key],dec(key,perm))
    print(perm,round(cur),dec(key,perm)[:50],flush=True)
print(best)
