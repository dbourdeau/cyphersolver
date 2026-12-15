"""Held-out test of frozen K1 as pre-registered in frozen/PREREG_K1.md."""
import sys, random, collections, json
K={}
for l in open('frozen/K1_wu_key.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('char'): continue
    f=l.rstrip('\n').split('\t')
    if f[2] in ('A','B'): K[f[1]]=f[0]
clear=''.join(l.strip() for l in open('data/T267_clear.txt',encoding='utf8') if not l.startswith('#'))
BIG=set(clear[i:i+2] for i in range(len(clear)-1))
import os
def body(path):
    alt=path.replace('.tsv','_as_tested.tsv')
    if os.path.exists(alt): path=alt  # form 5 of 7152 was read after the registered run; the run used this file
    rows=[l.rstrip('\n').split('\t') for l in open(path,encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
    rows=[r for r in rows if 'struck' not in (r[6] if len(r)>6 else '')]
    g=[r[4] for r in rows]
    # marker located on reading or alternative (structural, key-independent)
    i=next(k for k,r in enumerate(rows) if r[4]=='0582' or '0582' in r[5].split('/'))
    j=i+1
    if g[j]=='1378': j+=1
    return g[:j], g[j:]
def coherence(groups,key):
    dec=[key.get(x) for x in groups]
    pairs=[(a,b) for a,b in zip(dec,dec[1:]) if a and b]
    hits=sum(1 for a,b in pairs if a+b in BIG)
    return len(pairs),hits,dec
random.seed(20261209)
res={}
for cat in sys.argv[1:]:
    head,b=body(f'transcription_B/T{cat}.tsv')
    cov=sum(1 for x in b if x in K)/len(b)
    npairs,hits,dec=coherence(b,K)
    real=hits/npairs if npairs else 0
    codes=list(K.keys()); chars=list(K.values()); nulls=[]
    for _ in range(1000):
        random.shuffle(chars); NK=dict(zip(codes,chars))
        n2,h2,_=coherence(b,NK); nulls.append(h2/n2 if n2 else 0)
    mx=max(nulls); mean=sum(nulls)/len(nulls)
    verdict='undecided' if npairs<20 else ('PASS' if real>=mx and real>=3*mean else 'FAIL')
    res[cat]=dict(n_body=len(b),coverage=round(cov,3),pairs=npairs,bigram_hits=hits,coherence=round(real,3),null_mean=round(mean,4),null_max=round(mx,4),verdict=verdict,header=head)
    print(cat,json.dumps({k:v for k,v in res[cat].items() if k!='header'}))
    print('  ', ''.join(d if d else '·' for d in dec))
json.dump(res,open('data/heldout_K1_result.json','w'),ensure_ascii=False,indent=1)
