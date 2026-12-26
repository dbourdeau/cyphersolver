import random,sys
K,O=sys.argv[1:3]
key={}
for l in open(K,encoding='utf8').read().splitlines()[1:]:
    c,k,v=l.split('\t')[:3]; key[c]=(k,v)
def n(s):
    s=s.lower()
    for a,b in zip('äöüy','aoui'): s=s.replace(a,b)
    return s.replace('ß','ss')
def ok(a,b):
    a,b=n(a),n(b)
    if not a or not b: return False
    return a==b if min(len(a),len(b))<4 else a[:4]==b[:4]
def load(f): return [l.split('\t') for l in open(f,encoding='utf8').read().splitlines() if l and l[0]!='#']
random.seed(2512); ctl=[]
kinds={}
for c,(k,v) in key.items(): kinds.setdefault(k,[]).append(c)
for _ in range(200):
    d={}
    for k,cs in kinds.items():
        vs=[key[c][1] for c in cs]; random.shuffle(vs); d.update(zip(cs,vs))
    ctl.append(d)
print({k:len(v) for k,v in kinds.items()})
for f in ('glossed_codes.tsv','dashed_codes.tsv'):
    R=load(O+'/'+f); s=lambda d:sum(ok(d.get(r[0],''),r[1]) for r in R)/len(R)
    real={c:v for c,(k,v) in key.items()}
    for r in R: print(f[:6],r[0],'|',r[1],'|',key.get(r[0]),ok(real.get(r[0],''),r[1]))
    cs=[s(d) for d in ctl]; print('SCORE',f,len(R),round(s(real),3),'temoins max',round(max(cs),3),'moy',round(sum(cs)/200,4))
