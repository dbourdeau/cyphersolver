#!/usr/bin/env python3
"""One measure: letter-trigram score of the decode of a page, true key against 2,000 shuffled keys (seed 1525)."""
import sys,re,random,math,collections,unicodedata
from decode import key,items
C=sys.argv[1]; page=sys.argv[2]
def norm(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z]','',s.replace('j','i').replace('v','u').replace('&','et'))
def lines(f,a=None,b=None):
    L=open(f'{C}/{f}',encoding='utf8',errors='replace').read().splitlines(); return L[a:b]
L=lines('pg56498.txt'); s=[i for i,x in enumerate(L) if x.startswith('*** ')]
txt=norm(' '.join(L[s[0]+1:s[1]])+' '+' '.join(lines('pg61705.txt',12768,16006+400))+' '+' '.join(lines('pg61706.txt',9640,13384)))
A=26; tri=collections.Counter(txt[i:i+3] for i in range(len(txt)-2)); bi=collections.Counter(txt[i:i+2] for i in range(len(txt)-1)); uni=collections.Counter(txt); N=len(txt)
from functools import lru_cache
@lru_cache(None)
def lp(t):
    p1=(uni[t[2]]+.5)/(N+.5*A); p2=(bi[t[1:]]+20*p1)/(uni[t[1]]+20)
    return math.log((tri[t]+10*p2)/(bi[t[:2]]+10))
k=key('key.tsv')
runs=[[]]
for l in open(page,encoding='utf8'):
    if '\t' not in l: continue
    for t in items(l.rstrip('\n').split('\t')[1]):
        t=t.lstrip('~')
        if t[0]=='(' or t=='<hole>' or t not in k: runs.append([])
        elif k[t]: runs[-1].append(t)
runs=[r for r in runs if r]
def sc(k):
    s=n=0
    for r in runs:
        x=norm(''.join(k[t] for t in r))
        for i in range(len(x)-2): s+=lp(x[i:i+3]); n+=1
    return s/n,n
true,n=sc(k); S=[s for s in k if k[s]]; V=[k[s] for s in S]; R=random.Random(1525); z=[]
for _ in range(2000):
    R.shuffle(V); z.append(sc(dict(zip(S,V)))[0])
m=sum(z)/len(z); sd=(sum((x-m)**2 for x in z)/len(z))**.5
print(f'model letters {N}; signs scored {sum(map(len,runs))} in {len(runs)} runs; trigrams {n}')
print(f'true key {true:.4f}; shuffled mean {m:.4f} sd {sd:.4f} max {max(z):.4f}; z {(true-m)/sd:.1f}; shuffled >= true: {sum(x>=true for x in z)}/2000')
print('PASS' if true>max(z) else 'FAIL')
