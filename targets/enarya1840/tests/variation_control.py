"""Written by the claims reviewer (a separate model). What if a sign varies in a way that misleads both readers alike?
Needs oromo_sample.txt (see repeats.py)."""
import re,random,collections,numpy as np
import re,collections,itertools
def L(f):
    d={}
    for r in open(f,encoding='utf8'):
        p=r.rstrip('\n').split('\t')
        if len(p)<2 or not re.match(r'\d+\.\d+',p[0]): print('skip',p);continue
        d[p[0]]='+'.join(x.split('/')[0] for x in p[1].split('+'))
    return d
A=L('../signs_reader1.tsv');B=L('../signs_reader2.tsv')
src=open('repeats.py',encoding='utf8').read()
t=re.sub(r'[^a-z ]',' ',open('oromo_sample.txt',encoding='utf8').read().lower().replace("'",''))
C=['ch','dh','ny','ph','sh','ts']
exec(src[src.index('def syl'):src.index('S=[s for')])
S=[s for w in t.split() for s in syl(w)]
print('syllable tokens',len(S),'types',len(set(S)))
K=[k for k in A if A[k]!='?' and B[k]!='?' and not(A[k]=='O' and B[k]=='O')]
ln=np.array([int(k.split('.')[0]) for k in K]);n=len(K)
def cnt(a,b):
    c=collections.Counter(zip(a,b));out={}
    for g in (2,3):
        c=collections.defaultdict(list)
        for i in range(n-g+1):
            if ln[i]==ln[i+g-1]: c[tuple(zip(a[i:i+g],b[i:i+g]))].append(i)
        out[g]=sum(1 for v in c.values() for p in range(len(v)) for q in range(p+1,len(v)) if v[q]-v[p]>=g)
    out['d']=sum(a[i]==a[i+1] and b[i]==b[i+1] for i in range(n-1) if ln[i]==ln[i+1]);return out
def agr(a,b):
    pa=sum(v*(v-1) for v in collections.Counter(a).values());pb=sum(v*(v-1) for v in collections.Counter(b).values());pab=sum(v*(v-1) for v in collections.Counter(zip(a,b)).values());return pab/pa,pab/pb
print('real',cnt([A[k] for k in K],[B[k] for k in K]),agr([A[k] for k in K],[B[k] for k in K]))
def sim(kind,e,s=0,N=200,seed=11):
    rng=random.Random(seed);R=[];G=[];T=[]
    for _ in range(N):
        k=rng.randrange(len(S)-n);x=S[k:k+n];ty=sorted(set(x));T.append(len(ty));rng.shuffle(ty)
        if kind=='fold57': m={y:i%57 for i,y in enumerate(ty)}
        else: m={y:i for i,y in enumerate(ty)}
        x=[m[y] for y in x];M=max(x)+1
        x=[rng.choice(x) if rng.random()<s else y for y in x]  # shared: sign itself varies
        if kind=='near': # confusions only among neighbours in shape order
            q=[[ (y+rng.choice((-2,-1,1,2)))%M if rng.random()<e else y for y in x] for _ in (0,1)]
        else: q=[[rng.choice(x) if rng.random()<e else y for y in x] for _ in (0,1)]
        if kind=='fold57' : q[0]=[y%33 for y in q[0]]
        else: q[0]=[y%33 for y in q[0]];q[1]=[y%57 for y in q[1]]
        R.append(cnt(*q));G.append(agr(*q))
    f=lambda k:np.array([r[k] for r in R])
    print(kind,'e',e,'shared',s,'agr',np.round(np.mean(G,0),2),'types',round(np.mean(T)),'tri mean',f(3).mean(),'min/max',f(3).min(),f(3).max(),'share<=3',(f(3)<=3).mean(),'<=11',(f(3)<=11).mean(),'| bi mean',f(2).mean(),'<=82',(f(2)<=82).mean(),'| dbl',f('d').mean(),f('d').max())
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 1000
sim('fold57',.15,N=N,seed=5);sim('fold57',.15,.2,N=N,seed=6);sim('fold57',.15,.3,N=N,seed=6)
