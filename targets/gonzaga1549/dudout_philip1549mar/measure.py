import re,random,unicodedata,json
from decode import key,lines
def norm(s):
    s=s.lower().replace('ñ','n~')
    s=unicodedata.normalize('NFD',s);s=''.join(c for c in s if not unicodedata.combining(c)).replace('n~','n')
    s=re.sub('[^a-z]','',s).replace('v','u').replace('y','i').replace('j','i').replace('h','')
    return re.sub(r'(t)\1|(f)\2|(s)\3|(l)\4',lambda m:m.group(0)[0],s)
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
ref=''.join(l.split('\t')[1] for l in open('A_clear_c17r.txt',encoding='utf8') if re.match(r'R\d\d\t',l))
ref=re.sub(r'\{[^}]*\}','',ref.replace('[?]',''));R=norm(ref)
sg=[s for _,t in lines('A_signs_reader1.txt') for s in t if not s.endswith('_')]
k=key();used=sorted({s for s in sg if s in k})
sc=lambda m:1-ed(norm(''.join(re.sub(r'[\[\]?]','',m.get(s,'')) for s in sg)),R)/len(R)
real=sc(k);rnd=random.Random(15490318);C=[]
for _ in range(2000):
    v=[k[s] for s in used];rnd.shuffle(v);C.append(sc(dict(zip(used,v))))
C.sort()
r=dict(ref_letters=len(R),signs=len(sg),types=len(used),no_value=sorted({s for s in sg if s not in k}),score=round(real,4),controls=2000,best=round(C[-1],4),median=round(C[1000],4),passed=real>=.85 and real-C[-1]>=.30)
json.dump(r,open('A_result.json','w'),indent=1);print(r)
