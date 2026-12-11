"""Test 2: K1 decode of a telegram aligned against a clear crib text (see frozen/PREREG_K1_test2_item8.md)."""
import csv, random, sys, json
cat, cribf, start = sys.argv[1], sys.argv[2], sys.argv[3]
K={}
for l in open('frozen/K1_wu_key.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('char'): continue
    f=l.rstrip('\n').split('\t')
    if f[2] in ('A','B'): K[f[1]]=f[0]
crib=''.join(l.strip() for l in open(cribf,encoding='utf8') if not l.startswith('#'))
crib=crib[crib.index(start):]
rows=list(csv.DictReader(open(f'data/settled_{cat}.tsv',encoding='utf8'),delimiter='\t'))
seq=[r['settled'] if r['settled'] else (r['A'].split('|')[0] if r['A'] and '?' not in r['A'] else r['B']) for r in rows]
i=seq.index('0582')+1
if seq[i]=='1378': i+=1
body=seq[i:]
def nw(dec,crib):
    n,m=len(dec),len(crib)
    S=[[0]*(m+1) for _ in range(n+1)]
    for a in range(1,n+1): S[a][0]=-a
    for b in range(1,m+1): S[0][b]=-b
    for a in range(1,n+1):
        da=dec[a-1]
        for b in range(1,m+1):
            s=3 if (da and da==crib[b-1]) else -1
            S[a][b]=max(S[a-1][b-1]+s,S[a-1][b]-1,S[a][b-1]-1)
    a,b=n,m; pairs=[]
    while a>0 and b>0:
        da=dec[a-1]; s=3 if (da and da==crib[b-1]) else -1
        if S[a][b]==S[a-1][b-1]+s: pairs.append((a-1,b-1)); a-=1; b-=1
        elif S[a][b]==S[a-1][b]-1: a-=1
        else: b-=1
    return pairs[::-1]
def score(key):
    dec=[key.get(x) for x in body]
    pr=nw(dec,crib)
    nd=sum(1 for d in dec if d)
    hit=sum(1 for a,b in pr if dec[a] and dec[a]==crib[b])
    return hit/nd if nd else 0, nd, hit, pr, dec
real,nd,hit,pr,dec=score(K)
random.seed(20261210)
codes=list(K); chars=list(K.values()); nulls=[]
for _ in range(1000):
    random.shuffle(chars); nulls.append(score(dict(zip(codes,chars)))[0])
res=dict(telegram=cat,decoded=nd,matching=hit,share=round(real,3),null_mean=round(sum(nulls)/len(nulls),3),null_max=round(max(nulls),3),
         verdict='PASS' if real>=0.5 and real>=max(nulls) else 'FAIL')
print(json.dumps(res,ensure_ascii=False))
json.dump(dict(res,alignment=[(body[a],dec[a],crib[b]) for a,b in pr]),open(f'data/test2_{cat}_result.json','w'),ensure_ascii=False)
