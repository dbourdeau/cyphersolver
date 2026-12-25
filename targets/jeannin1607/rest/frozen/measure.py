#!/usr/bin/env python3
"""One measure on the held-out page f. 115r (see PREREG.md)."""
import random,sys
from decode import *
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def dec(k,rows): return norm(''.join(v for _,c in decode(rows,k) for v,t in c if t=='v').replace('#','#'))
if __name__=='__main__':
    key=load_key('key.tsv'); rows=list(load_signs('signs_115r.txt'))
    gloss=norm(''.join(l.split(' | ',1)[1] for l in open('gloss_115r.txt',encoding='utf-8') if ' | ' in l))
    ag=lambda k:(lambda d:1-lev(d,gloss)/max(len(d),len(gloss)))(dec(k,rows))
    real=ag(key); rng=random.Random(1607)
    A=[s for s,v in key.items() if len(v)==1]; B=[s for s,v in key.items() if len(v)>1 and v[0]!='*']
    res=[]
    for _ in range(200):
        k=dict(key)
        for G in (A,B):
            v=[key[s] for s in G]; rng.shuffle(v); k.update(zip(G,v))
        res.append(ag(k))
    print('signs',sum(1 for _,t in rows for s in t if s[0]!='{'),'letters',len(dec(key,rows)),'gloss',len(gloss))
    print('agreement %.4f best control %.4f mean %.4f'%(real,max(res),sum(res)/200)); print('PASS' if real>=.85 and real>=max(res)+.3 else 'FAIL')
