"""Single measurement on view 0162 (PREREG.md). python3 -I -B measure.py"""
import json,re,random
from pathlib import Path
H=Path(__file__).resolve().parent
key={}
for l in (H.parent/'key_v1.tsv').read_text().splitlines()[1:]:
    s,v,t,_=l.split('\t')
    if s.isdigit() and t=='1':key[s]=v
lex=set()
for p in (H/'lexicon_pages.txt').read_text().split():
    t=(json.load(open(p)).get('transcript') or '').lower().replace('ij','y').replace('ÿ','y').replace('j','i').replace('v','u')
    lex.update(w for w in re.findall('[a-z]+',t) if len(w)>=2)
toks=[l.split('\t')[1] for l in (H/'holdout_0162_tokens.txt').read_text().splitlines()]
two=[t for t in toks if len(t)==2 and t in key]
def score(K):
    s=''.join(K[t] for t in two);n=len(s);best=[0]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]
        for j in range(max(0,i-20),i-1):
            if s[j:i] in lex:best[i]=max(best[i],best[j]+i-j)
    return best[n]/n,s
r,s=score(key)
rng=random.Random(20261223);nums=sorted(key);vals=[key[x] for x in nums];w=[]
for _ in range(200):
    v=vals[:];rng.shuffle(v);w.append(score(dict(zip(nums,v)))[0])
print(json.dumps({'letters':len(s),'lexicon_words':len(lex),'score':round(r,4),'witness_best':round(max(w),4),'witness_mean':round(sum(w)/len(w),4),'pass':r>=0.85 and r>=max(w)+0.30}))
print(s)
