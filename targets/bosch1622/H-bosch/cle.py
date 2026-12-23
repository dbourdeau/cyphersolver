import re,json,random,unicodedata,collections,sys
def norm(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('ß','ss').replace('j','i').replace('v','u').replace('’',"'").strip()
    while True:
        u=re.sub(r"^(de|du|la|le|les|des)\s+|^[dl]'",'',t)
        if u==t: break
        t=u
    return re.sub('[^a-z]','',t)
G=[]
for l in open('releve-gloses.tsv').read().splitlines()[1:]:
    f=l.split('\t');n=[x.strip() for x in f[3].split('.') if x.strip()];g=norm(f[4]) if f[4]!='-' else ''
    let=len(n)>=3 and all(x=='?' or int(re.sub(r'\D','',x) or 99)<=30 for x in n)
    G.append(dict(id=f[0],n=n,g=g,brut=f[4],let=let,en=f[5],eg=f[6]))
num=lambda x:re.sub(r'\D','',x)
def al(n,g,K):
    a,b=len(n),len(g);D=[[0]*(b+1) for _ in range(a+1)];c=lambda i,j:0 if K.get(num(n[i-1]))==g[j-1] else 1
    for i in range(a+1):
        for j in range(b+1): D[i][j]=i+j if not i or not j else min(D[i-1][j-1]+c(i,j),D[i-1][j]+1,D[i][j-1]+1)
    i,j=a,b;r=[]
    while i or j:
        if i and j and D[i][j]==D[i-1][j-1]+c(i,j): i-=1;j-=1;r.append((i,j))
        elif i and D[i][j]==D[i-1][j]+1: i-=1;r.append((i,None))
        else: j-=1;r.append((None,j))
    return r[::-1]
def key(S):
    V=collections.defaultdict(collections.Counter);S=[s for s in S if s['let'] and s['g']]
    mk=lambda:{n:c.most_common(1)[0][0] for n,c in V.items() if c.most_common(1)[0][1]*2>sum(c.values())}
    for s in S:
        if len(s['n'])==len(s['g']):
            for x,y in zip(s['n'],s['g']):
                if '?' not in x: V[num(x)][y]+=1
    K1=mk()
    for s in S:
        if len(s['n'])!=len(s['g']):
            r=al(s['n'],s['g'],K1);ok=[i is not None and j is not None and K1.get(num(s['n'][i]))==s['g'][j] for i,j in r]
            for q,(i,j) in enumerate(r):
                if i is None or j is None or '?' in s['n'][i]: continue
                if (q==0 or ok[q-1]) and (q==len(r)-1 or ok[q+1]): V[num(s['n'][i])][s['g'][j]]+=1
    return mk(),V
def score(H,K):
    h=t=0
    for s in H:
        for i,j in al(s['n'],s['g'],K):
            if i is not None and num(s['n'][i]) in K: t+=1;h+= j is not None and K[num(s['n'][i])]==s['g'][j]
    return h,t
if sys.argv[1]=='essai':
    ho=set(open('holdout.txt').read().split());T=[s for s in G if s['id'] not in ho];H=[s for s in G if s['id'] in ho and s['let'] and s['g']]
    K,_=key(T);h,t=score(H,K);r=random.Random(20261222);ks=list(K);v=list(K.values());W=[]
    for _ in range(2000): r.shuffle(v);a,b=score(H,dict(zip(ks,v)));W.append(a/b if b else 0)
    R=dict(groupes_train=sum(s['let'] and bool(s['g']) for s in T),groupes_ecart=len(H),nombres_cle=len(K),justes=h,couvertes=t,taux=h/t if t else 0,temoin_moyen=sum(W)/2000,temoin_max=max(W),REUSSI=bool(t>=15 and h/t>=.8 and h/t>max(W)))
    json.dump(R,open('resultat-ecart.json','x'),indent=1);print(R)
else:
    K,V=key(G);C=collections.defaultdict(list)
    for s in G:
        if not s['let'] and s['g']: C['.'.join(s['n'])].append([s['brut'],s['en'],s['eg'],s['id']])
    json.dump(dict(lettres=dict(sorted(K.items(),key=lambda x:int(x[0]))),votes={n:dict(c) for n,c in sorted(V.items(),key=lambda x:int(x[0]))},codes=C),open('cle-111-112.json','x'),indent=1,ensure_ascii=False)
    print(K,len(K));print({n:dict(c) for n,c in V.items() if len(c)>1});print(json.dumps(C,ensure_ascii=False))
