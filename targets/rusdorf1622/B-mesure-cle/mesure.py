import hashlib,random,json,collections,sys
R=[l.rstrip('\n').split('\t') for l in open('paires-relues.tsv')][1:]
n=lambda s:s.lower().replace('j','i').replace('v','u')
W=[]
for r in R:
    nb=r[2].split('.')
    if len(nb)>1 and '[' not in r[3] and len(nb)==len(r[3]): W.append((r[0]+'-'+r[1],nb,n(r[3])))
W.sort(key=lambda w:hashlib.sha256(('rusdorf-A|'+w[0]).encode()).hexdigest())
k=(2*len(W)+2)//3; L,T=W[:k],W[k:]
def learn(ws):
    c=collections.defaultdict(collections.Counter)
    for _,a,b in ws:
        for x,y in zip(a,b): c[x][y]+=1
    K={}
    for x,d in c.items():
        m=d.most_common(2)
        if len(m)==1 or m[0][1]>m[1][1]: K[x]=m[0][0]
    return K,{x:dict(d) for x,d in c.items() if len(d)>1}
if sys.argv[1]=='gel':
    K,conf=learn(L); json.dump({'cle':K,'conflits':conf,'appris':[w[0] for w in L],'test':[w[0] for w in T]},open('cle-gelee.json','x'),indent=1,sort_keys=True)
    print(len(W),len(L),len(T),len(K),conf,[w[0] for w in T])
else:
    K=json.load(open('cle-gelee.json'))['cle']
    P=[(x,y) for _,a,b in T for x,y in zip(a,b)]; C=[p for p in P if p[0] in K]
    f=lambda K:sum(K[x]==y for x,y in C)/len(C)
    s=f(K); rnd=random.Random(20261222); ks=sorted(K); vs=[K[x] for x in ks]; S=[]
    for _ in range(5000): rnd.shuffle(vs); S.append(f(dict(zip(ks,vs))))
    ok=len(C)/len(P)>=.5 and len(C)>=15 and s>=.85 and s>=max(S)+.30
    out=dict(positions=len(P),couvertes=len(C),justes=round(s*len(C)),accord=s,temoin_moyen=sum(S)/5000,temoin_max=max(S),temoins_ge=sum(x>=s for x in S),
      mots={w[0]+' '+w[2]:''.join(K.get(x,'?') for x in w[1]) for w in T},PASSE=ok)
    json.dump(out,open('resultat.json','x'),indent=1); print(json.dumps(out,indent=1))
