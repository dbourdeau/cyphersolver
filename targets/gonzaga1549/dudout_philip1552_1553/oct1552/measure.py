"""One measure of PROTOCOL.md: decoded runs fitted inside Andrew Beling's clear text of c. 33r-v."""
import re,random,unicodedata,json,sys
sys.path.insert(0,'.')
from decode import key,lines
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('ñ','n'));s=''.join(c for c in s if not unicodedata.combining(c))
    s=re.sub('[^a-z]','',s).replace('v','u').replace('y','i').replace('j','i').replace('h','')
    return re.sub(r'(t)\1|(f)\2|(s)\3|(l)\4',lambda m:m.group(0)[0],s)
def fit(a,b):                       # whole of a, any stretch of b; returns distance
    p=[0]*(len(b)+1)
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1):q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return min(p)
ref=''.join(l.split('\t')[1].rstrip('\n') for l in open('clear_c33_beling_consensus.txt',encoding='utf8') if '\t' in l)
for a,b in (('Mag^t.','Magestad'),('M^t.','Magestad'),('Embax^or','Embaxador'),('m^te','mente'),('⟨',''),('⟩','')):ref=ref.replace(a,b)
R=norm(ref)
runs={}
for a,t in lines('signs_reader1.txt'):runs.setdefault(a[0],[]).extend(s for s in t if not s.endswith('_'))
k=key();used=sorted({s for t in runs.values() for s in t if s in k})
dec=lambda t,m:norm(''.join(re.sub(r'[\[\]?]','',m.get(s,'')) for s in t))
def score(names,m):
    d=n=0
    for r in names:
        x=dec(runs[r],m)
        if len(x)<25:continue
        d+=fit(x,R);n+=len(x)
    return 1-d/n,n
prim,n=score('EF',k);sec={r:[round(v,4) for v in score(r,k)] for r in runs};al,na=score(list(runs),k)
rnd=random.Random(15521006);C=[]
for _ in range(int(sys.argv[1]) if len(sys.argv)>1 else 2000):
    v=[k[s] for s in used];rnd.shuffle(v);C.append(score('EF',dict(zip(used,v)))[0])
C.sort()
r=dict(ref_letters=len(R),signs=sum(map(len,runs.values())),types=len(used),no_value=sorted({s for t in runs.values() for s in t if s not in k}),
 primary_E_F=round(prim,4),primary_letters=n,controls=len(C),best=round(C[-1],4),median=round(C[len(C)//2],4),passed=prim>=.85 and prim-C[-1]>=.30,by_run_score_letters=sec,all_runs=[round(al,4),na])
json.dump(r,open('result.json','w'),indent=1);print(json.dumps(r))
