import sys,collections,random
D=sys.argv[1]
seg=[l.rstrip('\n').split('|') for l in open(D+'/verification/segments_as_searched.txt')]
al=[l.rstrip('\n').split('|')[1].split() for l in open(D+'/verification/alignment1710_frozen.txt')]
key=collections.defaultdict(collections.Counter);occ=collections.defaultdict(list)
for i,(s,a) in enumerate(zip(seg,al)):
    g=[x.split('=')[0] for x in a]; h=s[1].split()
    d=[(j,x,y) for j,(x,y) in enumerate(zip(g,h)) if x!=y]; print('S%d'%(i+1),len(g),len(h),d)
    print('  ',''.join(x.split('=')[1] for x in a));
    for j,x in enumerate(a):
        k,v=x.split('='); occ[k].append('S%d.%d'%(i+1,j+1)); key[k][v]+=1
multi={k:dict(v) for k,v in key.items() if len(v)>1};print('conflits',multi)
n=sum(sum(v.values()) for v in key.values());print('groupes',n,'distincts',len(key),'repetes',sum(sum(v.values())>1 for v in key.values()))
K={k:[x for x,_ in v.most_common() if x!='?'][:1] for k,v in key.items()};K={k:v[0] for k,v in K.items() if v}
def score(K):
    hit=tot=0
    for l in open(D+'/verification/letter1708_htr.txt'):
        t,g=l.strip().split('|');g=g.split();m=len(t);F=[0]*(m+1)
        for x in g:
            vs=[K[k] for k in (x,'-'+x) if k in K]
            if not vs: continue
            tot+=max(map(len,vs)) if len(vs)==1 else len(vs[0]);N=F[:]
            for v in vs:
                L=len(v);p=t.find(v)
                while p>=0:
                    N[p+L]=max(N[p+L],F[p]+L);p=t.find(v,p+1)
            for j in range(1,m+1):N[j]=max(N[j],N[j-1])
            F=N
        hit+=F[m]
    return hit/tot,hit,tot
if len(sys.argv)>2:
    r=score(K);rng=random.Random(1708);c=[]
    for _ in range(200):
        P={}
        by=collections.defaultdict(list)
        for k,v in K.items():by[len(v)].append(k)
        for L,ks in by.items():
            vs=[K[k] for k in ks];rng.shuffle(vs);P.update(zip(ks,vs))
        c.append(score(P)[0])
    print('1708 reel',r,'temoins max',max(c),'moy',sum(c)/200)
