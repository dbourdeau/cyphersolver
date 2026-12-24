import re,sys,random,collections
KEYP={'p1','p2','p3','p5','p6'}; TEST={'p4','p7','p8'}
nz=lambda c:{'v':'u','j':'i'}.get(c,c)
pages=collections.defaultdict(list); pg=None; bad=0
for ln in open(sys.argv[1],encoding='utf-8'):
    if ln[0]=='#':continue
    if ln[0]=='@': pg=ln[1:3]; continue
    for a,b in re.findall(r'\{([^=}]*)=\s*([^}]*)\}',ln):
        n=a.split(); b=b.strip()
        if len(n)!=len(b): print('LENGTH',pg,a,b,len(n),len(b)); bad+=1; continue
        pages[pg]+=[(x,nz(c)) for x,c in zip(n,b)]
if bad: sys.exit(1)
if len(sys.argv)>2 and sys.argv[2]=='check':
    print('tokens',sum(map(len,pages.values()))); sys.exit()
c=collections.defaultdict(collections.Counter)
for p in KEYP:
    for x,l in pages[p]:
        if l!='.': c[x.rstrip('?')][l]+=1
key={x:v.most_common(1)[0][0] for x,v in c.items()}
T=[(p,x.rstrip('?'),l) for p in sorted(TEST) for x,l in pages[p] if l!='.']
sc=lambda k:sum(k.get(x)==l for _,x,l in T)
print('tokens',{p:len(v) for p,v in sorted(pages.items())},'total',sum(map(len,pages.values())))
print('distinct',len({x.rstrip('?') for v in pages.values() for x,_ in v}),'key',len(key))
s=sc(key); r=random.Random(1698); ks=sorted(key); best=0
for _ in range(200):
    v=[key[k] for k in ks]; r.shuffle(v); best=max(best,sc(dict(zip(ks,v))))
print('test',s,'of',len(T),round(s/len(T),4),'best shuffled',best,round(best/len(T),4))
for p in sorted(TEST):
    t=[(x,l) for q,x,l in T if q==p]; print(p,sum(key.get(x)==l for x,l in t),len(t))
print('misses',[(p,x,l,key.get(x)) for p,x,l in T if key.get(x)!=l])
agree=sum(key[x.rstrip('?')]==l for p in KEYP for x,l in pages[p] if l!='.'); print('key pages self-agreement',agree,sum(l!='.' for p in KEYP for _,l in pages[p]))
with open(sys.argv[2],'w') as f:
    f.write('number\tletter\tcount_key_pages\tothers\tgrade\n')
    for x in sorted(key,key=int):
        m=c[x].most_common(); f.write(f"{x}\t{m[0][0]}\t{m[0][1]}\t{' '.join(f'{a}:{b}' for a,b in m[1:])}\t{'firm' if m[0][1]>1 else 'proposed'}\n")
