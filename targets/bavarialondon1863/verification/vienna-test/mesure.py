import json,random,re,unicodedata
n=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
K={int(g):[y for y in map(n,x['v'].split('/')) if y] for g,x in json.load(open('cle-vienne-gelee.json'))['T'].items()}
K={g:v for g,v in K.items() if v}
P={};c=None
for w in ' '.join(l for l in open('groupes.txt') if l[0]!='#').split():
    if w[0]=='[':c=w[1:-1];P[c]=[]
    else:g,v=w.split('=');P[c].append((int(g),n(v)))
ok=lambda vs,c:any(v==c or (min(len(v),len(c))>=3 and (v.startswith(c) or c.startswith(v))) for v in vs)
def m(ps,k,d=0):
    x=[(g,c) for g,c in ps if c and g-d in k];return sum(ok(k[g-d],c) for g,c in x),len(x)
def perm(r):
    ks=sorted(K);vs=[K[k] for k in ks];r.shuffle(vs);return dict(zip(ks,vs))
A=sum(P.values(),[]);r=random.Random(349)
for p in P:print(p,'groupes',len(P[p]),'accords/couverts',m(P[p],K))
a,b=m(A,K);w=[m(A,perm(r))[0]/b for _ in range(2000)]
print(f'MESURE 1 : {a}/{b} = {a/b:.3f} ; temoins max {max(w):.3f} moy {sum(w)/2000:.3f} ; >=obs {sum(x>=a/b for x in w)}/2000')
best=lambda k:max((*m(A,k,d),d) for d in range(-3999,4000))
o=best(K);t=[best(perm(r))[0] for _ in range(200)]
print('MESURE 2 : (accords, couverts, k) =',o,'; temoins max',max(t),'moy',sum(t)/200)
print('detail couverts:',[(g,c,'/'.join(K[g])) for g,c in A if c and g in K])
D={}
for g,c in A:D.setdefault(g,set()).add(c)
print('codes distincts',len(D),'gloses',sum(any(v) for v in D.values()),'codes min/max',min(D),max(D))
print('plusieurs gloses:',{g:v for g,v in D.items() if len(v)>1})
