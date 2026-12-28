import re,random,collections,sys
W=str.maketrans({'u':'v','w':'v','j':'i','y':'i','k':'c'})
n=lambda s:s.translate(W)
P=[(l.split('\t')) for l in open('pairs.tsv').read().split('\n') if l and l[0]!='#']
P=[(s,[int(x) for x in a.split()],n(g)) for s,a,g in P]
def align(nums,g,t):
    # edit distance alignment; returns list of (num,letter or None)
    a,b=len(nums),len(g); D=[[0]*(b+1) for _ in range(a+1)]
    for i in range(a+1):
        for j in range(b+1):
            if i==j==0: continue
            c=[]
            if i: c.append(D[i-1][j]+1.01)
            if j: c.append(D[i][j-1]+1.01)
            if i and j:
                k=t.get(nums[i-1]); c.append(D[i-1][j-1]+(0 if k==g[j-1] else .5 if k is None else 1))
            D[i][j]=min(c)
    i,j=a,b;o=[]
    while i or j:
        if i and j:
            k=t.get(nums[i-1])
            if abs(D[i][j]-D[i-1][j-1]-(0 if k==g[j-1] else .5 if k is None else 1))<1e-9: o.append((nums[i-1],g[j-1]));i-=1;j-=1;continue
        if i and abs(D[i][j]-D[i-1][j]-1.01)<1e-9: o.append((nums[i-1],None));i-=1
        else: j-=1
    return o[::-1]
def learn(R):
    C=collections.defaultdict(collections.Counter)
    for _,a,g in R:
        if len(a)==len(g):
            for x,y in zip(a,g): C[x][y]+=1
    t={x:c.most_common(1)[0][0] for x,c in C.items()}
    for _,a,g in R:
        if len(a)!=len(g):
            for x,y in align(a,g,t):
                if y: C[x][y]+=1
    return {x:c.most_common(1)[0][0] for x,c in C.items()},C
def score(R,t):
    ok=k=0;miss=[]
    for _,a,g in R:
        for x,y in align(a,g,t):
            if x in t:
                k+=1; ok+=t[x]==y
                if t[x]!=y: miss.append((x,t[x],y,g))
    return ok,k,sum(len(a) for _,a,_ in R),miss
def test(tr,te,name):
    t,_=learn(tr); ok,k,N,m=score(te,t); random.seed(1556); c=[]
    ks=sorted(t); 
    for _ in range(200):
        v=[t[x] for x in ks]; random.shuffle(v); o,kk,_,_=score(te,dict(zip(ks,v))); c.append(o/kk)
    print(f'{name}: table {len(t)} numbers; known {k} of {N}; agree {ok} = {ok/k:.4f}; 200 shuffled best {max(c):.4f} mean {sum(c)/200:.4f}'); print('  differences',m)
A=[p for p in P if p[0]!='16'];B=[p for p in P if p[0]=='16']
if __name__=='__main__':
    test(A,B,'Test 1 (learn 20-21, test 16)'); test(B,A,'reverse')
    t,C=learn(P); print('table from all pairs',len(t)); 
    for x in sorted(C): print(x,dict(C[x]))
    J=[]
    for l in open('june.tsv'):
        if l[0]=='#':continue
        s=l.rstrip('\n').split('\t')[2]
        for w in re.findall(r'\{[^}]*\}|\d+',s): J.append(None if w[0]=='{' else int(w))
    # trigram model from the print
    T=re.sub('[^a-z]','',n(open(sys.argv[1],encoding='utf8').read().lower().replace('ſ','s')))
    import math
    tri=collections.Counter(T[i:i+3] for i in range(len(T)-2)); bi=collections.Counter(T[i:i+2] for i in range(len(T)-2))
    lp=lambda s:math.log((tri[s]+.5)/(bi[s[:2]]+.5*24))
    def sc(t):
        st=''.join(t.get(x,'#') if x else '#' for x in J); v=[lp(st[i:i+3]) for i in range(len(st)-2) if '#' not in st[i:i+3]]
        return sum(v)/len(v),st
    r,st=sc(t); print('Test 2: June numbers',sum(x is not None for x in J),'known',sum(x in t for x in J if x),'unknown',sorted({x for x in J if x and x not in t})); print(st)
    L=sorted(set(t.values())); random.seed(2806); c=[]
    for _ in range(200):
        q=L[:];random.shuffle(q);M=dict(zip(L,q)); c.append(sc({x:M[y] for x,y in t.items()})[0])
    print(f'  mean log-prob per trigram {r:.3f}; 200 permuted best {max(c):.3f} mean {sum(c)/200:.3f}')
