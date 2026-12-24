import sys,re,random,unicodedata
from collections import Counter,defaultdict
W=sys.argv[1]; R=random.Random(12211)
rows=[]
for l in open(W+'/copie1/copie1.tsv',encoding='utf8'):
    p,n,a,b=l.rstrip('\n').split('\t'); rows.append([p,int(n),a.split(),b])
for r in rows:
    if r[0]=='kn20-186' and r[1]==7: assert r[2][-2:]==['4080','5151']; r[2]=r[2][:-2]
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(re.sub(r'[^a-z]+',' ',s).split())
M=[r for r in rows if r[0].startswith('kn20') and r[3]!='-']; tail=[g for r in rows if r[0]=='kn20-189' and r[3]=='-' for g in r[2]]
T=[r for r in rows if r[0].startswith('kn18')]
print('rows',len(M),'groups',sum(len(r[2]) for r in M),'tail',len(tail),'Tat',sum(len(r[2]) for r in T))
def tri(s): s=' '+s+' '; return frozenset(s[i:i+3] for i in range(len(s)-2))
def jac(a,b): return len(a&b)/len(a|b)
gl=[norm(r[3]) for r in M]; G=[r[2] for r in M]; n=len(M)
def simmat(gloss):
    t=[tri(x) for x in gloss]; return [[jac(a,b) for b in t] for a in t]
def pairs(G,f):
    w=defaultdict(list)
    for i,r in enumerate(G):
        for g in r:
            k=f(g)
            if k is not None: w[k].append(i)
    c=Counter()
    for v in w.values():
        for x in range(len(v)):
            for y in range(x): 
                if v[x]!=v[y]: c[(v[y],v[x])]+=1
    return list(c.items())
def T1(G,S,f,N,rng):
    P=pairs(G,f); tot=sum(c for _,c in P)
    if not tot: return None
    def st(o): return sum(c*S[o[i]][o[j]] for (i,j),c in P)/tot
    obs=st(range(n)); sh=[]
    for _ in range(N):
        o=list(range(n)); rng.shuffle(o); sh.append(st(o))
    return tot,obs,sum(sh)/N,max(sh),(1+sum(s>=obs for s in sh))/(N+1)
S0=simmat(gl); S1=simmat([' '.join(gl[max(0,i-1):i+2]) for i in range(n)])
four=lambda h:(lambda g:h(g) if len(g)==4 else None)
F={'whole':lambda g:g,'last3':four(lambda g:g[1:]),'last2':four(lambda g:g[2:]),'first3':four(lambda g:g[:3]),'first2':four(lambda g:g[:2])}
for k,f in F.items():
    for nm,S in(('row',S0),('row+-1',S1)): print('T1',k,nm,'pairs %d obs %.4f mean %.4f max %.4f p %.4f'%T1(G,S,f,2000,R))
# artificial codes
fw=Counter(' '.join(gl).split()); common={w for w,c in fw.items() if c>=4}
def units(s):
    u=[]
    for w in s.split():
        if w in common: u.append(w)
        else: u+=[w[i:i+3] for i in range(0,len(w),3)]
    return u
U=[units(s) for s in gl]; target=len and sum(c for _,c in pairs(G,F['whole']))
uf=Counter(x for u in U for x in u)
print('artificial units',sum(map(len,U)),'types',len(uf),'target pairs',target)
def synth(q,rng):
    goal=target*(1-q)
    def make(a):
        ids={};nx=[0]
        def fresh(): nx[0]+=1; return 'x%d'%nx[0]
        for x,c in uf.items(): ids[x]=[fresh() for _ in range(max(1,round(c*a)))]
        g=[[rng.choice(ids[x]) for x in u] for u in U]
        return g
    best=None
    for a in [i/40 for i in range(1,81)]:
        g=make(a); t=sum(c for _,c in pairs(g,F['whole']))
        if best is None or abs(t-goal)<abs(best[0]-goal): best=(t,g)
    g=best[1]; extra=target-best[0]
    if q:   # add nulls from a small pool until pair count is reached
        k=0
        while sum(c for _,c in pairs(g,F['whole']))<target and k<400:
            g[rng.randrange(n)].append('N%d'%rng.randrange(12)); k+=1
    return g
for q in(0,.5):
    ps=[];pc=[]
    for _ in range(200):
        g=synth(q,R); r=T1(g,S0,F['whole'],200,R); ps.append(r[4]); pc.append(r[0])
    print('POWER nulls',q,'p<.05: %.3f'%(sum(p<.05 for p in ps)/200),'p<.01: %.3f'%(sum(p<.01 for p in ps)/200),'mean pairs %.1f'%(sum(pc)/200))
# T2
B=[i for i in range(n) if M[i][0] in('kn20-185','kn20-186','kn20-187')]; H=[i for i in range(n) if i not in B]; tr=[tri(x) for x in gl]
def T2(G,rng,N=200):
    key=defaultdict(set)
    for i in B:
        for g in G[i]: key[g].add(i)
    hit={h:[i for g in G[h] for i in key.get(g,())] for h in H}; use=[h for h in H if hit[h]]
    def cont(h,i): return len(tr[h]&tr[i])/len(tr[h])
    base={h:sum(cont(h,i) for i in B)/len(B) for h in H}
    def st(m): return sum(sum(cont(m[h],i) for i in hit[h])/len(hit[h])-base[m[h]] for h in use)/len(use)
    obs=st({h:h for h in H}); sh=[]
    for _ in range(N):
        p=H[:]; rng.shuffle(p); sh.append(st(dict(zip(H,p))))
    return len(use),obs,sum(sh)/N,max(sh),sum(s>=obs for s in sh)
print('T2 held rows',len(H),'with key %d obs %.4f mean %.4f max %.4f shuffles>=obs %d/200'%T2(G,R))
pw=[T2(synth(0,R),R) for _ in range(100)]; print('T2 artificial: pass share %.2f'%(sum(x[4]==0 for x in pw)/100))
# T3
def near(seq):
    c=0
    for i,a in enumerate(seq):
        for b in seq[i+1:i+21]:
            if len(a)==len(b)==4 and sum(x!=y for x,y in zip(a,b))==1: c+=1
    return c
def T3(seq,nm):
    o=near(seq); s=seq[:]; sh=[]
    for _ in range(2000): R.shuffle(s); sh.append(near(s))
    print('T3',nm,'obs',o,'mean %.2f max %d p %.4f'%(sum(sh)/2000,max(sh),(1+sum(x>=o for x in sh))/2001))
body=[g for r in G for g in r]; T3(body,'Morkov body'); T3([g for r in T for g in r[2]],'Tatishchev (exploratory)'); T3(tail,'tail (exploratory)')
# T4
def T4(gs,nm):
    d={g for g in gs if len(g)==4}; k=len(d)
    print('T4',nm,'distinct',k,'doubles %.3f (0.271)'%(sum(any(g[i]==g[i+1] for i in range(3)) for g in d)/k),'zeros %.3f (0.100)'%(sum(g[1:].count('0') for g in d)/3/k),'first figure',sorted(Counter(g[0] for g in d).items()))
T4(body,'Morkov body');T4(tail,'tail');T4([g for r in T for g in r[2]],'Tatishchev')
def step(g): return len(g)==4 and len({int(g[i+1])-int(g[i]) for i in range(3)})==1 and g[0]!=g[1]
print('exploratory step groups body',[g for g in body if step(g)],'tail',[g for g in tail if step(g)],'expected share',sum(step(str(i)) for i in range(1000,10000))/9000)
