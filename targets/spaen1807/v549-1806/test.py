#!/usr/bin/env python3
# usage: python3 -I -B test.py   (run from this folder)
import random, re
N=10000
mp={'v':'','+':'-','o':'"','#':'+',':':'°','_':''}
def split(c):
    m=re.fullmatch(r'(\d+|\?)(.*)',c); return m[1],m[2]
A={}
for l in open('../vienna_contribution/march/key.tsv',encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if p[0]!='code': A[p[0]]=p[1]
B={}
for l in open('../../vanhaeften1798/validation/src/pairs-2312/TABLE-v5.tsv',encoding='utf-8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>2 and p[2]=='sure': B[p[0]]=p[1]
G=[]
for l in open('groups.txt',encoding='utf-8'):
    if l.startswith('L'): G+=[split(t.rstrip('?') if t!='?' else '?_') for t in l.split()[1:]]
print('positions',len(G),'unread numbers',sum(n=='?' for n,s in G))
for name,K,f in (('A spaen1807',A,lambda s:s),('B vanhaeften v5 sure',B,lambda s:mp[s])):
    R=random.Random(549)
    H=sum(n+f(s) in K for n,s in G)
    by={}
    for c in K: n,s=split(c); by[s]=by.get(s,0)+1
    r=[]
    for i in range(N):
        T=set(str(x)+s for s,k in by.items() for x in R.sample(range(1,1000),k))
        r.append(sum(n+f(s2) in T for n,s2 in G))
    mk=[s for n,s in G]; q=[]
    for i in range(N):
        R.shuffle(mk); q.append(sum(n+f(s) in K for (n,_),s in zip(G,mk)))
    bare={split(c)[0] for c in K}
    Hb=sum(n in bare for n,s in G)
    rb=max(sum(n in T for n,s in G) for T in (set(map(str,R.sample(range(1,1000),len(bare)))) for i in range(N)))
    print(name,'H',H,'of',len(G),'| random tables mean %.2f max %d'%(sum(r)/N,max(r)),'| marks permuted mean %.2f max %d >=H %d'%(sum(q)/N,max(q),sum(x>=H for x in q)),'| bare',Hb,'max',rb,'|','PASS' if H>=10 and H>max(r) else 'not passed')
