# usage: test_june.py key_may.tsv copy_numbers.txt copy_letters.txt   (rule: PROTOCOL.md, points 3-5)
import re,sys,random,collections,unicodedata
def norm(c):
    c=''.join(x for x in unicodedata.normalize('NFD',c.lower()) if not unicodedata.combining(x))
    return c.replace('v','u').replace('j','i')
key={}
for l in open(sys.argv[1],encoding='utf-8').read().splitlines()[1:]:
    f=l.split('\t'); key[f[0]]=f[1]
def pages(fn):
    d=collections.OrderedDict(); p=None
    for l in open(fn,encoding='utf-8'):
        if l[0]=='#': continue
        if l[0]=='@': p=l[1:].strip(); d.setdefault(p,[]); continue
        d[p]+=re.findall(r'\{([^}]*)\}',l)
    return d
A=pages(sys.argv[2]); B=pages(sys.argv[3])
N={p:[x.rstrip('?') for s in v for x in s.split()] for p,v in A.items()}
L={p:list(re.sub('[^a-z]','',re.sub('.\\?','',norm(' '.join(v))))) for p,v in B.items()}  # doubtful and illegible letters left out
def align(a,b):
    prev=[0]*(len(b)+1)
    for x in a:
        cur=[0]
        for j,y in enumerate(b): cur.append(max(prev[j]+(x==y),prev[j+1],cur[j]))
        prev=cur
    return prev[-1]
def run(k):
    r={}
    for p in N:
        d=[k.get(x,'#') for x in N[p]]; d=[c for c in d if c!='-']
        if d or L.get(p): r[p]=(align(d,L.get(p,[])),max(len(d),len(L.get(p,[]))))
    return r
r=run(key); m=sum(a for a,_ in r.values()); n=sum(b for _,b in r.values())
print('numbers',sum(map(len,N.values())),'legible letters',sum(map(len,L.values())))
print('not in the May key',dict(collections.Counter(x for v in N.values() for x in v if x not in key)))
for p,(a,b) in r.items(): print(p,a,'of',b,round(a/b,4))
print('ALL',m,'of',n,round(m/n,4))
g=random.Random(5061698); ks=sorted(key); best=(0,0)
for _ in range(200):
    v=[key[k] for k in ks]; g.shuffle(v); q=run(dict(zip(ks,v))); a=sum(x for x,_ in q.values()); b=sum(y for _,y in q.values()); best=max(best,(a/b,a))
print('best of 200 shuffled keys',best[1],round(best[0],4)); print('PASS' if m/n>=.85 and m/n>=best[0]+.30 else 'FAIL')
