"""python3 measure.py copy_A.tsv target_12209.tsv nl.json.gz"""
import sys,csv,gzip,json,math,random,collections
from derive import runs,key
rs=runs(sys.argv[1]); K=key(rs); rnd=random.Random(12209)
lex=json.load(gzip.open(sys.argv[3])); tri=collections.Counter(); bi=collections.Counter()
for w,n in lex.items():
    w=w.lower().replace('ij','i').replace('y','i').replace('j','i')
    if not(w.isascii() and w.isalpha()): continue
    k=math.log(1+n)
    for i in range(len(w)-2): tri[w[i:i+3]]+=k; bi[w[i:i+2]]+=k
def lp(t): return math.log((tri[t]+.1)/(bi[t[:2]]+2.6))
def shuffled(k):
    a=list(k); v=[k[x] for x in a]; rnd.shuffle(v); return dict(zip(a,v))
def loo(sh=False):
    ok=n=tot=0
    for i,(v,c,g) in enumerate(rs):
        k=key(rs[:i]+rs[i+1:]); k=shuffled(k) if sh else k
        for x,l in zip(c,g):
            if x.endswith('?'): continue
            tot+=1
            if int(x) in k: n+=1; ok+=k[int(x)]==l
    return ok,n,tot
o=loo(); s=[a/b for a,b,_ in (loo(True) for _ in range(1000))]
print(f'internal: {len(rs)} runs, {o[0]}/{o[1]} right ({o[0]/o[1]:.3f}), covered {o[1]}/{o[2]}; shuffled median {sorted(s)[500]:.3f} best {max(s):.3f}')
P=list(csv.DictReader(open(sys.argv[2]),delimiter='\t'))
def dec(k,c): return ''.join(('#' if int(x)>=100 else k.get(int(x),'.')) for x in c.split())
def score(k,st):
    S=[lp(d[i:i+3]) for p in P if p['set']==st for d in [dec(k,p['cipher'])] for i in range(len(d)-2) if d[i:i+3].isalpha()]
    return sum(S)/len(S),len(S)
for st in ('autumn','april'):
    t,n=score(K,st); c=[score(shuffled(K),st)[0] for _ in range(10000)]
    g=[int(x) for p in P if p['set']==st for x in p['cipher'].split() if int(x)<100]
    ge=sum(x>=t for x in c)
    print(f"{st}: letters covered {sum(x in K for x in g)}/{len(g)}, trigrams {n}, score {t:.3f}, shuffled median {sorted(c)[5000]:.3f} best {max(c):.3f}, controls >= true {ge}/10000")
for p in P: print(p['passage'],dec(K,p['cipher']),sep='\t')
json.dump([[p['passage'],dec(K,p['cipher'])]+[dec(shuffled(K),p['cipher']) for _ in range(3)] for p in P],open('blind_material.json','w'))
