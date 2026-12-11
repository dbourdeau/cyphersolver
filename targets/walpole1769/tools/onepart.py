import random,re,sys
rows=[l.rstrip('\n').split('\t') for l in open(__import__('pathlib').Path(__file__).resolve().parent.parent/'transcription.tsv',encoding='utf-8') if not l.startswith('#')]
def toks(p): return re.findall(r"[A-Za-z']+|&",p)
pairs=[]
for n,p,g in rows:
    n=int(n); 
    if n>39: continue
    ws=toks(p); gs=[int(x) for x in g.split()]
    for i,x in enumerate(gs):
        j=min(len(ws)-1,round(i*(len(ws)-1)/max(1,len(gs)-1)))
        w=ws[j].lower().replace('&','and')
        pairs.append((x,w))
def spear(a,b):
    import statistics
    ra={v:i for i,v in enumerate(sorted(set(a)))}; rb={v:i for i,v in enumerate(sorted(set(b)))}
    A=[ra[x] for x in a];B=[rb[x] for x in b]
    ma,mb=sum(A)/len(A),sum(B)/len(B)
    num=sum((x-ma)*(y-mb) for x,y in zip(A,B)); den=(sum((x-ma)**2 for x in A)*sum((y-mb)**2 for y in B))**.5
    return num/den
xs=[p[0] for p in pairs if p[0]<4000]; ws=[p[1] for p in pairs if p[0]<4000]
r=spear(xs,ws); print('pairs',len(xs),'spearman group vs word alpha',round(r,3))
null=[]
for _ in range(2000):
    s=ws[:]; random.shuffle(s); null.append(spear(xs,s))
null.sort(); print('null 2.5/97.5%',round(null[50],3),round(null[1950],3))
# first-letter bins
from collections import defaultdict
d=defaultdict(list)
for x,w in zip(xs,ws): d[w[0]].append(x)
for k in sorted(d): print(k,len(d[k]),round(sum(d[k])/len(d[k])))
