# python3 -I -B mesure-t1.py copie glose  ; lignes "L1<TAB>..." dans les deux
import sys,random,re,unicodedata,collections
def norm(s):
    s=re.sub(r'\[\.\.\.\]','#',s); s=unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae'))
    return re.sub('[^a-z#]','',s).replace('j','i').replace('v','u')
def align(a,b):
    n,m=len(a),len(b); P=[[(0,0,None)]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1):
            if i==j==0: continue
            c=[]
            if i and j: c.append((P[i-1][j-1][0]+(a[i-1]!=b[j-1]),P[i-1][j-1][1]-(a[i-1]==b[j-1]),'d'))
            if i: c.append((P[i-1][j][0]+1,P[i-1][j][1],'u'))
            if j: c.append((P[i][j-1][0]+1,P[i][j-1][1],'l'))
            P[i][j]=min(c,key=lambda x:x[:2])
    i,j=n,m; r=[]
    while i or j:
        d=P[i][j][2]
        if d=='d': i-=1;j-=1;r.append((i,j))
        elif d=='u': i-=1;r.append((i,None))
        else: j-=1;r.append((None,j))
    return -P[n][m][1],r[::-1]
key={};org={}
for l in open('gel/key.tsv',encoding='utf8').read().splitlines()[1:]:
    n,v,b=l.split('\t'); v=v.split(',')[0]
    if len(v)==1 and int(n)<200: key[n]=v; org[n]='0006' if '0006' in b else '0007' if '0007' in b else 'contexte'
def load(p): return dict(l.rstrip('\n').split('\t')[:2] for l in open(p,encoding='utf8') if re.match(r'L\d+\t',l))
C={k:re.findall(r'(?<!\d)\d{3}(?!\d)',re.sub(r'\[(?!\.\.\.)[^\]]*\]','',v)) for k,v in load(sys.argv[1]).items()}
if len(sys.argv)<3:
    for k,g in C.items(): print(k,len(g),'groupes',''.join(key.get(x,'?') for x in g))
    sys.exit()
G={k:norm(v) for k,v in load(sys.argv[2]).items()}
S=[(k,C[k],G[k]) for k in C if k in G]
def score(t): return sum(align([t.get(x,'?') for x in g],c)[0] for _,g,c in S)
cov=sum(x in key for _,g,_ in S for x in g); tot=sum(len(g) for _,g,_ in S)
H=collections.defaultdict(lambda:[0,0]); pb=[]
for k,g,c in S:
    d=[key.get(x,'?') for x in g]; s,al=align(d,c); print(k,''.join(d),'|',c,'|',s,'/',sum(x in key for x in g),'/',len(g))
    for i,j in al:
        if i is None: pb.append((k,'-','-',c[j])); continue
        ok=j is not None and d[i]==c[j]
        if g[i] in key: H[org[g[i]]][0]+=ok; H[org[g[i]]][1]+=1
        if not ok: pb.append((k,i+1,g[i],d[i],'clair',c[j] if j is not None else '-'))
s=score(key); print(f'identiques {s} couverts {cov} groupes {tot} score {100*s/max(cov,1):.1f} % couverture {100*cov/max(tot,1):.1f} %')
print({k:tuple(v) for k,v in H.items()}); print('ecarts',*pb,sep='\n  ')
ok=True
for seed in (20261223,1,2):
    r=random.Random(seed); w=[]
    for _ in range(200):
        v=list(key.values()); r.shuffle(v); w.append(score(dict(zip(key,v))))
    print('graine',seed,f'temoins max {100*max(w)/max(cov,1):.1f} % moyenne {sum(w)/2/max(cov,1):.1f} %'); ok&=max(w)<s
print('NON CONCLUANT' if cov<30 else 'REUSSITE' if ok and s>=.9*cov else 'ECHEC')
