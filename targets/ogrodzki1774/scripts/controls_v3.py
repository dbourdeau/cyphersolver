#!/usr/bin/env python3
"""Controls for the Spa-key decode: 5,000 key shuffles and 5,000 ciphertext shuffles at seeds 20261112 and 7.
Score (v3) = junction score: mean log-prob of the letter trigrams that straddle the boundary between consecutive decoded groups (order-sensitive, not fooled by long word values), under mean log-prob per letter under a letter-trigram model trained on the 12 Deboli 1789 Polish clear despatches (120 kB; cyphersolver targets/deboli1789/clear),
applied to the decoded text with spaces removed. usage: controls.py key.tsv tx1 [tx2 ...]"""
import sys,gzip,json,math,random,unicodedata,re,csv
sys.argv_saved=list(sys.argv)
keyf=sys.argv[1]; txs=sys.argv[2:]
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ł','l')) if 'a'<=c<='z')
from collections import Counter
def build(lexs):
    tri=Counter(); bi=Counter()
    for f,w8 in lexs:
        d=json.load(gzip.open(f))
        for w,c in d.items():
            w='^'+strip(w)+'$'; c=(c if isinstance(c,(int,float)) else 1)*w8
            for i in range(len(w)-2): tri[w[i:i+3]]+=c; bi[w[i:i+2]]+=c
    return tri,bi
import glob
def build_text(files):
    tri=Counter(); bi=Counter()
    for f in files:
        t=strip(''.join(l for l in open(f,encoding='utf-8') if not l.startswith('#')))
        for i in range(len(t)-2): tri[t[i:i+3]]+=1; bi[t[i:i+2]]+=1
    return tri,bi
SCORER=sys.argv_saved[0].endswith('controls.py') and 'deboli'
tri,bi=build_text(sorted(glob.glob('/home/claude/zablocki1780/cs/targets/deboli1789/clear/*.txt')))
V=27
def score(t):
    t=strip(t)
    if len(t)<3: return -99
    s=0
    for i in range(len(t)-2):
        a=t[i:i+2]; s+=math.log((tri.get(t[i:i+3],0)+0.1)/(bi.get(a,0)+0.1*V))
    return s/(len(t)-2)
sys.argv=[sys.argv[0],keyf,txs[0]]
import importlib.util
spec=importlib.util.spec_from_file_location('dec','/home/claude/bb_ogrodzki/scripts/decode.py')
KEY={}
for r in csv.DictReader(open(keyf),delimiter='\t'): KEY[r['code']]=(r['value'],r['status'])
SUB={'a':1,'b':2,'c':3,'d':4,'e':5,'f':6}
groups=[]
for tx in txs:
    for l in open(tx):
        if l.startswith('#') or not l.strip() or l.startswith('CW'): continue
        rest=re.sub(r'\{.*?\}','',l.split(None,1)[1])
        for g in rest.split():
            m=re.match(r'^(\d+½?)\??(?:_([a-f]))?\??(\^)?\??$',g)
            if m: groups.append((m.group(1),m.group(2),bool(m.group(3))))
def dec(groups,K):
    out=[]  # v3: returns list of values
    for code,sub,dsh in groups:
        if code not in K: continue
        v=K[code]
        if v.startswith('#'): continue
        if sub: v=v[:-SUB[sub]] if len(v)>SUB[sub] else ''
        if dsh: v=v[1:]
        v=strip(v)
        if v: out.append(v)
    return out
def jscore(vs):
    s=0;n=0
    for a,b in zip(vs,vs[1:]):
        for t in ([a[-2:]+b[:1]] if len(a)>=2 else [])+([a[-1:]+b[:2]] if len(b)>=2 else []):
            s+=math.log((tri.get(t,0)+0.1)/(bi.get(t[:2],0)+0.1*V)); n+=1
    return s/max(n,1)
K0={c:v for c,(v,s) in KEY.items()}
real=jscore(dec(groups,K0))
res={'real':real,'n_groups':len(groups)}
codes=list(K0); vals=[K0[c] for c in codes]
for seed in (20261112,7):
    r=random.Random(seed); ks=[]
    for _ in range(5000):
        v=vals[:]; r.shuffle(v); ks.append(jscore(dec(groups,dict(zip(codes,v)))))
    r=random.Random(seed); cs=[]
    for _ in range(5000):
        g=groups[:]; r.shuffle(g); cs.append(jscore(dec(g,K0)))
    res[f'key_shuffle_{seed}']=dict(mean=sum(ks)/len(ks),max=max(ks),ge_real=sum(x>=real for x in ks),rank=1+sum(x>=real for x in ks))
    res[f'ct_shuffle_{seed}']=dict(mean=sum(cs)/len(cs),max=max(cs),ge_real=sum(x>=real for x in cs),rank=1+sum(x>=real for x in cs))
print(json.dumps(res,indent=1))
