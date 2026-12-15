"""Compare all eligible layouts anew for each permuted core. No vocabulary search."""
import collections, gzip, itertools, math, random, re
from replay import D, lines, core

text=gzip.decompress((D.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz').read_bytes()).decode('utf-8')
text=re.sub('[^а-я]','',text.lower().replace('ё','е').replace('й','и').replace('ъ','ь'))
def model(n):
    counts=collections.Counter(text[i:i+n] for i in range(len(text)-n+1))
    total=sum(counts.values())+0.5*30**n
    return collections.defaultdict(lambda:math.log(0.5/total),
        {k:math.log((v+0.5)/total) for k,v in counts.items()})
tri,bi=model(3),model(2)
def score(rows,t):
    value=weight=0
    for row in rows:
        for run in re.findall('[а-я]+',''.join(t.get(p,'?') or '_' for p in row)):
            if len(run)==2:
                value+=0.5*bi[run]
                weight+=0.5
            for i in range(len(run)-2):
                value+=tri[run[i:i+3]]
                weight+=1
    return value/max(1,weight)

layouts=collections.defaultdict(list)
trials=0
for n in range(20,61):
    for args in itertools.product(range(n),range(2),range(2),range(2)):
        trials+=1
        rows=tuple(sorted(tuple(p for _,_,p in pairs) for pairs,_ in lines(n,*args)))
        obs=[p for row in rows for p in row if '?' not in p]
        if len(obs)>=100 and sum(p in core for p in obs)>=.9*len(obs):
            layouts[rows].append((n,*args))
rank=sorted(((score(rows,core),rows) for rows in layouts),reverse=True)
best,win=rank[0]
print('Searched, retained, distinct, tied settings:',trials,sum(map(len,layouts.values())),len(rank),len(layouts[win]))
assert (49,4,1,1,0) in layouts[win] and (49,0,1,1,0) in layouts[win]
for sc,rows in rank:
    print(round(sc,5),layouts[rows][0])
rng=random.Random(126702)
codes=[p for p,v in core.items() if v.isalpha()]
letters=[core[p] for p in codes]
null=[]
for _ in range(2000):
    rng.shuffle(letters)
    t={**core,**dict(zip(codes,letters))}
    null.append(max(score(rows,t) for rows in layouts))
print('Null maximum, exceedances including ties, trials:',max(null),sum(x>=best for x in null),len(null))
