import sys,re,random
sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import *
# usage: calibrate.py key groups clear cote...
K=key(sys.argv[1]); cop=load(sys.argv[2]); cotes=sys.argv[4:]
cl={};c=None
for l in open(sys.argv[3],encoding='utf8'):
    m=re.match(r'\[(?:DCXXI\.)?([\d.]+)\]$',l.strip())
    if m: c=m.group(1); cl[c]=''; continue
    if c and not l.startswith('#'): cl[c]+=' '+l.strip()
W={}
for k in cotes:
    body={norm(x) for a,t in cop[k] if a=='T' for x in re.split(r'[^\w]+',t)}
    W[k]=[n for x in re.split(r'\s+',re.sub(r'\S*\[[^\]]*\]\S*',' ',cl.get(k,''))) for n in [norm(x)] if len(n)>=5 and n not in body]
def sc(K):
    r={}
    for k in cotes:
        d=decode(cop[k],K).replace('|',''); r[k]=(sum(w in d for w in W[k]),len(W[k]))
    return r
def tot(r): return sum(a for a,b in r.values())/max(1,sum(b for a,b in r.values()))
def shuf(K,R,cls):
    ks=list(K); o={}
    G={}
    for k in ks: G.setdefault(len(K[k]) if cls else 0,[]).append(k)
    for g in G.values():
        v=[K[k] for k in g]; R.shuffle(v); o.update(zip(g,v))
    return o
r=sc(K); t=tot(r)
R=random.Random(2512); a=max(tot(sc(shuf(K,R,False))) for _ in range(200))
R=random.Random(2513); b=max(tot(sc(shuf(K,R,True))) for _ in range(200))
print(f'global {sum(x for x,_ in r.values())}/{sum(y for _,y in r.values())} = {int(t*1000)/1000:.3f} | best of 200 free {a:.3f} | best of 200 same-length {b:.3f}')
print('PASS' if t>=.60 and t>=max(a,b)+.30 else 'FAIL')
for k in cotes:
    d=decode(cop[k],K).replace('|',''); print(k,r[k],'absent:',[w for w in W[k] if w not in d])
