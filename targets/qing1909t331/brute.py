import json,math,sys
from ctc import *
lm=json.load(open('../sunyatsen/lm_zh.json',encoding='utf8'))
uni=lm['uni']; bi=lm['bi']
tot=sum(uni.values()); 
def score(s):
    sc=0
    for i,c in enumerate(s):
        sc+=math.log((uni.get(c,0)+0.5)/tot)
    return sc/len(s)
g=groups()
body=[x for x in g[9:] if '?' not in x]   # after address+均鑒 and 洪
body=body[1:]
res=[]
for k in range(10000):
    kd=f'{k:04d}'
    p1=[''.join(str((int(a)-int(b))%10) for a,b in zip(x,kd)) for x in body]
    p2=[f'{(int(x)-k)%10000:04d}' for x in body]
    for name,p in (('dig',p1),('mod',p2)):
        s=''.join(ch(x) for x in p); res.append((score(s),name,kd,s[:40]))
res.sort(reverse=True)
for r in res[:15]: print(r)
