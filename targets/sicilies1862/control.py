"""The internal block-refit test. Run against original T31, never the revision."""
from replay import D, body, key
from collections import Counter
from itertools import product
import gzip, hashlib, json, math, random

data=(D.parents[1]/'lang/lexicons/it.json.gz').read_bytes()
assert hashlib.sha256(data).hexdigest()=='129f5bbb514a957d0504bf0011fe56fe8096915eef30ecda06223ed4e57d7cf8'
counts=Counter()
for word,n in json.loads(gzip.decompress(data)).items():
    if n>=20 and word.isascii() and word.isalpha():
        w=word.lower()
        for j in range(len(w)-2): counts[w[j:j+3]]+=n
abc='abcdefghijklmnopqrstuvwxyz'
llr={}
for a,b in product(abc,repeat=2):
    denom=sum(counts[a+b+c] for c in abc)+2.6
    for c in abc:
        llr[a+b+c]=math.log((counts[a+b+c]+.1)/denom)+math.log(26)
grid=[[key['canon_grid'].get(f'{r:02d},{c}') for c in range(10)] for r in range(27)]
def score(xs,k):
    result=0
    a=b=''
    for x in xs:
        if x>=300:
            a=b=''
            continue
        v=grid[(x//10-k//10)%27][(x-k)%10]
        if v is None or v.isdigit():
            if v is None:result-=2
            a=b=''
            continue
        for c in v:
            if c not in abc:
                a=b=''
            else:
                if a and b:result+=llr[a+b+c]
                a,b=b,c
    return result
def shuffled(xs):
    ys=xs.copy()
    i=0
    while i<len(xs):
        j=i
        while j<len(xs) and xs[j]<300:j+=1
        blocks=[xs[z:min(z+3,j)] for z in range(i,j,3)]
        rng.shuffle(blocks)
        ys[i:j]=sum(blocks,[])
        i=j+1
    return ys
def best(xs):
    return max(score(xs,k) for k in range(10,280))
rng=random.Random(583)
test=[body(n,True) for n in key['heldout_untouched']]
for k,xs in test:
    assert score(xs,k)==best(xs)
    print(k,score(xs,k))
observed=sum(score(xs,k) for k,xs in test)
null=[sum(best(shuffled(xs)) for k,xs in test) for _ in range(250)]
print('Original pooled score, maximum, ties or better, trials:',observed,max(null),sum(v>=observed for v in null),len(null))
assert sum(v>=observed for v in null)==2
