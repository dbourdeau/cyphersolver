import re,random,json
L={}
for r in open('CLE.tsv',encoding='utf-8'):
    if r[0]=='#': continue
    u,v=r.rstrip('\n').split('\t')
    if u[0]!='_' and len(u)<3:
        for c in v.split(): L[c]=u
W={'et':'_4','che':'_5','non':'_7','per':'_8','sig.':'261','v.a.':'267','di':'217','da':'217','del':'217','dal':'217'}
C=[x for l in open('RESERVE-2r2v.txt') for x in l.split() if x!='277']
def enc(L):
    o=[]
    for w in open('GLOSE-2r2v.txt').read().split():
        if w in W: o.append(W[w]); continue
        i=0
        while i<len(w):
            d=i+1<len(w) and w[i]==w[i+1]
            u=L.get(w[i])
            if u: o.append(u+("'" if d else ''))
            i+=2 if d else 1
    return o
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
g=enc(L); real=1-ed(C,g)/max(len(C),len(g))
R=random.Random(1644); us=sorted(set(L.values())); T=[]
for _ in range(200):
    v=us[:]; R.shuffle(v); m=dict(zip(us,v)); T.append((lambda h:1-ed(C,h)/max(len(C),len(h)))(enc({c:m[u] for c,u in L.items()})))
print(json.dumps(dict(unites_chiffre=len(C),unites_glose=len(g),accord=round(real,3),temoin_max=round(max(T),3),temoin_moy=round(sum(T)/200,3))))
