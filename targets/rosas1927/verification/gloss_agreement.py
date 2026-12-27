"""Round 1 test of LD27 on DCXXI.15.1471.1: letters agreeing with the period gloss, 200 shuffled keys (seed 1)."""
import sys,random,re,unicodedata,pathlib
H=pathlib.Path(__file__).resolve().parent
ns={}; exec((H/'keys.py').read_text(),ns); K=ns['K']['LD27']
def norm(s): return re.sub('[^a-zñ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','\0')) if not unicodedata.combining(c)).replace('\0','ñ'))
def lcs(a,b):
    p=[0]*(len(b)+1)
    for x in a:
        q=[0]
        for j,y in enumerate(b): q.append(p[j]+1 if x==y else max(p[j+1],q[j]))
        p=q
    return p[-1]
P=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf-8') if l.strip() and l[0]!='#']
P=[(a[1].lower().split('-'),norm(a[2])) for a in P if norm(a[2])]
n=sum(len(g) for g,_ in P); used=sorted({x for g,_ in P for x in g if x in K}); vals=[K[x] for x in used]
def score(k): return sum(lcs([k.get(x,'·') for x in g],t) for g,t in P)/n
s=score(K); r=random.Random(1); c=[]
for _ in range(200):
    v=vals[:]; r.shuffle(v); c.append(score(dict(zip(used,v))))
fl=lambda x:int(x*1000)/1000
print(f'runs {len(P)}, signs {n}, agreement {fl(s)}, best of 200 controls {fl(max(c))}, controls >= score {sum(x>=s for x in c)}; bar: 0.85 and {fl(max(c)+.3)}: {"PASS" if s>=.85 and s>=max(c)+.3 else "FAIL"}')
