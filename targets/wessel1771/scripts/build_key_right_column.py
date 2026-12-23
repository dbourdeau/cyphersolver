"""Key V: majority vote over glossed word pairs of the right column only.
Run from targets/wessel1771. A sign without a majority of at least two votes gets no value ("-")."""
import re,collections,unicodedata,json
def n(s):
    s=s.lower().replace('ł','l'); s=''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn' or c=='\u0328'); s=s.replace('j','i')
    s=unicodedata.normalize('NFC',s); return re.sub(r'[^a-ząęį]','',s)
V=collections.defaultdict(collections.Counter); used=tot=0; ex=collections.defaultdict(list)
for s in(26,27,28,29):
    cl={}
    for l in open(f'crib-pairs/K_s{s}.txt',encoding='utf-8'):
        m=re.match(r'(\S+) (CLAIR|SIGNES) : (.*)',l)
        if not m: continue
        a,b,c=m.groups()
        if b=='CLAIR': cl[a]=[n(w) for w in re.sub('∠',' ',c).split() if n(w)]
        else:
            W=[[t for t in w.split() if re.match(r'^[OUnCDLJr7VA]\*{0,2}$',t)] for w in c.replace('∠','').split('/')]; W=[w for w in W if w]
            C=cl.get(a,[])
            # alignement DP des mots de meme longueur
            i=j=0; import functools
            @functools.lru_cache(None)
            def f(i,j):
                if i==len(C) or j==len(W): return (0,())
                b=max(f(i+1,j),f(i,j+1),key=lambda x:x[0])
                if len(C[i])==len(W[j]):
                    q=f(i+1,j+1); q=(q[0]+len(W[j]),((i,j),)+q[1]); b=max(b,q,key=lambda x:x[0])
                return b
            for i,j in f(0,0)[1]:
                used+=1
                for x,y in zip(C[i],W[j]): V[y][x]+=1; ex[y].append((a,C[i],' '.join(W[j])))
            tot+=len(W)
print('mots apparies',used,'sur',tot)
K={}
for t,c in sorted(V.items(),key=lambda x:-sum(x[1].values())):
    b,k=c.most_common(1)[0]; N=sum(c.values()); ok=k>=2 and k/N>=.5
    if ok: K[t]=b
    print(t,b if ok else '-',f'{k}/{N}',dict(c.most_common(4)))
print(json.dumps(K,ensure_ascii=False,sort_keys=True))
for t in('r','r*','U**','U*','D**','7*','J**'): print(t,ex[t][:12])
