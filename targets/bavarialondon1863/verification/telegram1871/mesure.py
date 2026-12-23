import re,random,unicodedata,sys
n=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
def pairs(f):
    return [(int(w.split('=')[0]),[x for x in map(n,w.split('=')[1].split('/')) if x]) for l in open(f) for w in l.split() if '=' in w]
K={}
for l in open('cle-1863-gelee.tsv'):
    c=l.split('\t')
    if c[0].isdigit():
        v=[x for x in map(n,c[1].split('/')) if x]
        if v:K[int(c[0])]=v
if sys.argv[1]=='2':
    for g,v in pairs('construction.txt'):K.setdefault(g,[]);K[g]+=[x for x in v if x not in K[g]]
P=pairs(sys.argv[2])
eq=lambda a,b:a==b or (min(len(a),len(b))>=3 and (a.startswith(b) or b.startswith(a)))
ok=lambda k,v:any(eq(a,b) for a in k for b in v)
C=[(g,v) for g,v in P if g in K and v]
a=sum(ok(K[g],v) for g,v in C);R=random.Random(359);ks=sorted(K);w=[]
for _ in range(200):
    v=[K[k] for k in ks];R.shuffle(v);Q=dict(zip(ks,v));w.append(sum(ok(Q[g],x) for g,x in C)/len(C))
s=a/len(C)
print('clé',len(K),'codes ; paires',len(P),'couvertes',len(C),'accords',a,f'score {s:.3f} ; témoins max {max(w):.3f} moy {sum(w)/200:.3f}')
print('codes distincts couverts',len({g for g,_ in C}),'dont accord',len({g for g,v in C if ok(K[g],v)}))
print('désaccords',[(g,K[g],v) for g,v in C if not ok(K[g],v)])
print('ATTEINT' if len(C)>=10 and s>=.85 and s>=max(w)+.30 else 'NON ATTEINT')
