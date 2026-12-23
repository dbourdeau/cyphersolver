import sys,collections,random
W=sys.argv[1]
K={}
for l in open(W+'/verification/key_1708_1710_frozen.tsv'):
    p=l.rstrip('\n').split('\t')
    if p[0]!='group' and p[1]!='-': K[p[0]]=p[1].split('/')[0]
T=[('R%d'%(i+1),l.split()) for i,l in enumerate(x for x in open(W+'/transcription/resolution1706.txt') if x[0]!='#')]
C=dict(l.strip().split('|') for l in open(W+'/verification/clear1706_normalised.txt'))
def score(K):
    out=[];H=TT=0
    for r,g in T:
        t=C[r];m=len(t);F=[0]*(m+1);tot=0
        for x in g:
            if x not in K: continue
            v=K[x];L=len(v);tot+=L;N=F[:];p=t.find(v)
            while p>=0:
                N[p+L]=max(N[p+L],F[p]+L);p=t.find(v,p+1)
            for j in range(1,m+1):N[j]=max(N[j],N[j-1])
            F=N
        out.append((r,F[m],tot));H+=F[m];TT+=tot
    return H/TT,H,TT,out
g=[x for _,a in T for x in a]
print('groupes',{r:len(a) for r,a in T},len(g),'distincts',len(set(g)),'couverts par la cle publiee',sum(x in K for x in g),'distincts couverts',len({x for x in g if x in K}))
print('reel',score(K))
rng=random.Random(1706);c=[]
for _ in range(200):
    by=collections.defaultdict(list);P={}
    for k,v in K.items():by[len(v)].append(k)
    for L,ks in by.items():
        vs=[K[k] for k in ks];rng.shuffle(vs);P.update(zip(ks,vs))
    c.append(score(P)[0])
print('temoins max %.4f moy %.4f'%(max(c),sum(c)/200))
