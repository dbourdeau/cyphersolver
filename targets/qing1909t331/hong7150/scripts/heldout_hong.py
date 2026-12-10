import random, json, sys
K={}
for l in open('frozen/H1_hong_key.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('char'): continue
    f=l.rstrip('\n').split('\t'); K[f[1]]=f[0]
ref=''
for p in ['data/sheng7150_printed.txt','data/T267_clear.txt','data/item8_taotai_clear.txt','data/ref_item121_clear.txt']:
    ref+='|'+''.join(l.strip() for l in open(p,encoding='utf8') if not l.startswith('#'))
BIG=set(ref[i:i+2] for i in range(len(ref)-1))
def body(cat):
    rows=[l.rstrip('\n').split('\t') for l in open(f'transcription_B/T{cat}.tsv',encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
    rows=[r for r in rows if 'struck' not in (r[6] if len(r)>6 else '') or 'possibly' in (r[6] if len(r)>6 else '')]
    i=next(k for k,r in enumerate(rows) if r[4]=='3163' or '3163' in r[5].split('/'))
    return [r[4] for r in rows[i+1:]]
def coh(b,key):
    d=[key.get(x) for x in b]; pr=[(a,c) for a,c in zip(d,d[1:]) if a and c]
    return len(pr), sum(1 for a,c in pr if a+c in BIG), d
random.seed(20261211); res={}
for cat in ['7144','7145','7148','7153']:
    b=body(cat); n,h,d=coh(b,K); real=h/n if n else 0
    codes=list(K); chars=list(K.values()); nulls=[]
    for _ in range(1000):
        random.shuffle(chars); n2,h2,_=coh(b,dict(zip(codes,chars))); nulls.append(h2/n2 if n2 else 0)
    mx=max(nulls); mean=sum(nulls)/len(nulls)
    v='undecided' if n<15 else ('PASS' if real>=mx and real>=3*mean else 'FAIL')
    res[cat]=dict(body=len(b),coverage=round(sum(1 for x in b if x in K)/len(b),3),pairs=n,hits=h,coherence=round(real,3),null_mean=round(mean,4),null_max=round(mx,4),verdict=v)
    print(cat,json.dumps(res[cat])); print('  ',''.join(x if x else '·' for x in d))
json.dump(res,open('data/heldout_H1_result.json','w'),ensure_ascii=False,indent=1)
