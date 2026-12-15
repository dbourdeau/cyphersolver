# Scorer C (declared in FREEZE_v3.txt R5): adjacent decoded value pairs found in training plaintext pairs. python3 -I
import json, random, statistics, sys
pairs=set(tuple(p) for p in json.load(open('key/scorerC_pairs_v3.json')))
key={}
for l in open('key/key_v3.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('code'): continue
    c,v,s,*_=l.split('\t')
    if v!='?': key[c]=v.lower()
gs=[g.rstrip('abcdefu') for l in open(sys.argv[1]) if l.startswith('H') for g in l.split()[1:]]
def score(k,g):
    d=[k.get(x) for x in g]; return sum(1 for a,b in zip(d,d[1:]) if a and b and (a,b) in pairs)
real=score(key,gs); res={'n':len(gs),'real_C':real}
codes=list(key); vals=[key[c] for c in codes]
for seed in (20261112,7):
    r=random.Random(seed); ks=[]
    for _ in range(5000):
        v=vals[:]; r.shuffle(v); ks.append(score(dict(zip(codes,v)),gs))
    r=random.Random(seed); cs=[]
    for _ in range(5000):
        g=gs[:]; r.shuffle(g); cs.append(score(key,g))
    res[str(seed)]={'key_mean':round(statistics.mean(ks),2),'key_max':max(ks),'key_ge':sum(x>=real for x in ks),
                    'ct_mean':round(statistics.mean(cs),2),'ct_max':max(cs),'ct_ge':sum(x>=real for x in cs)}
print(json.dumps(res))
