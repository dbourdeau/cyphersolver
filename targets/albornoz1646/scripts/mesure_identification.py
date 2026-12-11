import sys,random,unicodedata,re,os
W=sys.argv[1]
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=s.replace('ç','z'); s=re.sub('[^a-z]','',s)
    for a,b in (('v','u'),('b','u'),('j','i'),('y','i')): s=s.replace(a,b)
    return s
def loadkey(f):
    k={}
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p=l.rstrip('\n').split('\t')
        if len(p)>=2 and p[0] and p[1]: k.setdefault(p[0],p[1])
    return k
MARKS='+÷=≠‡ˣᶜ?°'
def dec(toks,k):
    out=[]
    for t in toks:
        if t in k: out.append(k[t]); continue
        b=''.join(c for c in t if c not in MARKS)
        if b in k: out.append(k[b])
    return norm(''.join(out))
def lcs(a,b):
    prev=[0]*(len(b)+1)
    for x in a:
        cur=[0]
        for j,y in enumerate(b): cur.append(prev[j]+1 if x==y else max(prev[j+1],cur[j]))
        prev=cur
    return prev[-1]
def toks(f): return [t for l in open(f,encoding='utf-8') if not l.startswith('#') for t in l.split()]
T=toks(os.path.join(W,'transcr_v125.txt'))+toks(os.path.join(W,'transcr_v133_134.txt'))
G=norm(open(os.path.join(W,'gloss_v125.txt')).read()+open(os.path.join(W,'gloss_v133.txt')).read())
print('jetons',len(T),'glose',len(G))
for name in ('K1','K2','K3'):
    k=loadkey(os.path.join(W,'key_%s.tsv'%name)); d=dec(T,k); s=lcs(d,G)/len(G)
    keys=list(k); vals=[k[x] for x in keys]; ctr=[]
    for seed in range(200):
        r=random.Random(seed); v=vals[:]; r.shuffle(v); kk=dict(zip(keys,v)); ctr.append(lcs(dec(T,kk),G)/len(G))
    ctr.sort(); p99=ctr[197]; mx=ctr[-1]; med=ctr[100]
    ok = s>=p99 and s>=mx+0.10
    print(f'{name}: score {s:.3f} | temoins mediane {med:.3f} p99 {p99:.3f} max {mx:.3f} | famille identifiee: {ok} | seuil maison 0.85/+0.30: {s>=0.85 and s>=mx+0.30}')
    print('  decode:',d[:200])
