# corpus.jsonl -> lexicon, bigrams, learned spelling-edit costs. Held-out docs (hash%50==0) excluded from counts.
import json,re,collections,math,pickle,zlib,sys
W=re.compile(r'^[α-ω]+$')
uni=collections.Counter();bi=collections.Counter();pairs=collections.Counter();held=[];nd=0;hits=[]
sem=re.compile(r'(?:^| )(σ(?:η|ι|ει|ηι|οι|υ|ε)μ(?:ει|ι|η|ε|ηι)?ον) ((?:\S+ ?){1,9})')
for l in open('corpus.jsonl',encoding='utf8'):
    d=json.loads(l);nd+=1
    o=d['o'].replace('_','')
    for m in sem.finditer(o): hits.append((d['n'],m[1],m[2],o[max(0,m.start()-60):m.start()]))
    if re.search(r'(σημειον|σημιον|σιμιον|σειμιον|σημηον)[,.·;]*( δε)?[,.·;]* (εχισ |εχεισ )?ο ?τ[ιε]',o): print('left out',d['n']);continue
    if zlib.crc32(d['f'].encode())%50==0: held.append(d);continue
    prev='<'
    for w in d['r'].replace('_','').split():
        w=re.sub(r'[^α-ω#~]','',w)
        if not w: continue
        if not W.match(w): prev='<';continue
        uni[w]+=1;bi[prev,w]+=1;prev=w
    for a,b in d['p']: pairs[a,b]+=1
print('docs',nd,'held',len(held),'tokens',sum(uni.values()),'types',len(uni),'pairs',sum(pairs.values()))
# align orig/reg with multigraph units
U=['ει','αι','οι','ου','ευ','αυ']
def units(w):
    o=[];i=0
    while i<len(w):
        if w[i:i+2] in U:o.append(w[i:i+2]);i+=2
        else:o.append(w[i]);i+=1
    return o
ops=collections.Counter();tot=collections.Counter()
for w,c in uni.items():
    for u in units(w): tot[u]+=c
import functools
for (a,b),c in pairs.items():
    A=units(a);B=units(b)
    if abs(len(A)-len(B))>2: continue
    n,m=len(B),len(A);D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1):
            if i==0 and j==0: continue
            D[i][j]=min(([D[i-1][j-1]+(B[i-1]!=A[j-1])] if i and j else [])+([D[i-1][j]+1.01] if i else [])+([D[i][j-1]+1.01] if j else []))
    if D[n][m]>3.1: continue
    i,j=n,m
    while i or j:
        if i and j and abs(D[i][j]-D[i-1][j-1]-(B[i-1]!=A[j-1]))<1e-9:
            if B[i-1]!=A[j-1]: ops[B[i-1],A[j-1]]+=c
            i-=1;j-=1
        elif i and abs(D[i][j]-D[i-1][j]-1.01)<1e-9: ops[B[i-1],'']+=c;i-=1
        else: ops['',A[j-1]]+=c;j-=1
N=sum(tot.values())
cost={}
for (s,t),c in ops.items():
    if c<5: continue
    base=tot[s] if s else N
    cost[s,t]=-math.log(min(.5,c/max(base,1)))
for k,v in sorted(ops.items(),key=lambda x:-x[1])[:45]: print(k,v,round(cost.get(k,99),2),end=' | ')
print()
pickle.dump(dict(uni=dict(uni),bi=dict(bi),cost=cost,held=held),open('model.pkl','wb'))
print('--- SEM hits',len(hits));print(collections.Counter(h[1] for h in hits))
print(collections.Counter(h[2].split()[0] for h in hits).most_common(30))
json.dump(hits,open('hits.json','w',encoding='utf8'),ensure_ascii=False)
for h in hits:
    if re.match(r'οτ|οθ|επ[ιε]|ωσ|ινα',h[2]) or h[1]!='σημειον': print(h[0],'|',h[3][-45:],'|',h[1],h[2][:75])
