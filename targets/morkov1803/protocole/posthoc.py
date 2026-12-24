# Post hoc (written after the results of tests.py): exploratory only.
import sys,io,contextlib
W=sys.argv[1]; src=open(W+'/protocole/tests.py',encoding='utf8').read().split("for k,f in F.items():")
a=src[0]; b=src[1]; defs=b[b.index('# artificial codes'):b.index('for q in(0,.5):')]
exec(a+defs)
body=[g for r in G for g in r]; tat=[g for r in T for g in r[2]]
print('words',len(' '.join(gl).split()),'distinct words',len(fw))
c=Counter(body); print('top',c.most_common(16))
# a) shift of the gloss against the rows
def Tshift(d,N=2000):
    idx=[i for i in range(n) if 0<=i+d<n]; P=[((i,j),w) for (i,j),w in pairs(G,F['whole']) if i in idx and j in idx]; tot=sum(w for _,w in P)
    st=lambda o:sum(w*S0[o[i]][o[j]] for (i,j),w in P)/tot
    m={i:i+d for i in idx}; ob=st(m); v=list(m.values()); k=0
    for _ in range(N):
        R.shuffle(v); k+=st(dict(zip(idx,v)))>=ob
    return ob,(k+1)/(N+1)
print('a shift p:',{d:round(Tshift(d)[1],3) for d in range(-12,13)})
# b) without the frequent groups; power when most repeats are nulls
for m in(2,3): 
    r=T1(G,S0,lambda g:g if c[g]<=m else None,2000,R); print('b groups seen <=%d times: pairs %d obs %.4f mean %.4f p %.3f'%(m,r[0],r[1],r[2],r[4]))
for q in(.7,.8,.9):
    ps=[]
    for _ in range(100): ps.append(T1(synth(q,R),S0,F['whole'],200,R)[4])
    print('b power, share of repeats due to nulls',q,'p<.05 %.2f'%(sum(p<.05 for p in ps)/100))
# c) common stock
d=lambda s:set(g for g in s if len(g)==4)
def ov(x,y,nm):
    X,Y=d(x),d(y); print('c',nm,len(X),len(Y),'common',len(X&Y),'expected if even over 1000-9999 %.1f'%(len(X)*len(Y)/9000),sorted(X&Y))
ov(body,tat,'body/Tat');ov(body,tail,'body/tail');ov(tat,tail,'Tat/tail')
import math
for nm,s in(('body',body),('tail',tail),('Tat',tat)):
    s=[g for g in s if len(g)==4]; k=sum(v*(v-1)//2 for v in Counter(s).values()); print('c equal pairs inside',nm,k,'expected even %.1f'%(len(s)*(len(s)-1)/2/9000))
cm=set(tat)|set(tail); 
for f in range(1,5):
    X={g for g in d(body) if (c[g]==f if f<4 else c[g]>=4)}; print('c body groups seen',f if f<4 else '4+',len(X),'also in Tat %.3f'%(len(X&d(tat))/len(X)),'also in tail %.3f'%(len(X&d(tail))/len(X)))
# d) repeated neighbours
def big(s): return Counter(zip(s,s[1:]))
ab=big(body); print('d repeated neighbours in body',[(x,v) for x,v in ab.items() if v>1],'shared with Tat',[x for x in big(tat) if x in ab],'with tail',[x for x in big(tail) if x in ab])
s=body[:];z=[]
for _ in range(1000): R.shuffle(s); z.append(sum(v>1 for v in big(s).values()))
print('d shuffles mean %.2f max %d'%(sum(z)/1000,max(z)))
# e) monsieur le comte / same phrase
ph={}
for i in range(n):
    for L in(2,3):
        w=gl[i].split()
        for j in range(len(w)-L+1): ph.setdefault(' '.join(w[j:j+L]),set()).add(i)
P=set()
for v in ph.values():
    v=sorted(v); P|={(x,y) for y in v for x in v if x<y}
sh=lambda o:sum(len(set(G[o[i]])&set(G[o[j]])) for i,j in P)
ob=sh(range(n)); z=[]
for _ in range(2000): o=list(range(n)); R.shuffle(o); z.append(sh(o))
print('e row pairs with a common two-word phrase',len(P),'common groups',ob,'shuffles mean %.2f p %.3f'%(sum(z)/2000,(1+sum(x>=ob for x in z))/2001))
g=synth(0,R); print('e same count in one artificial code',sum(len(set(g[i])&set(g[j])) for i,j in P))
print('e rows monsieur/comte:',[(gl[i],G[i]) for i in range(n) if 'monsieur' in gl[i] or 'comte' in gl[i]])
# f) step groups tail v body, Fisher one-sided
def step(g): return len(g)==4 and len({int(g[i+1])-int(g[i]) for i in range(3)})==1 and g[0]!=g[1]
A=sum(map(step,tail));B_=sum(map(step,body));N1,N2=len(tail),len(body)
print('f step tail',A,N1,'body',B_,N2,'p %.2g'%(sum(math.comb(N1,k)*math.comb(N2,A+B_-k) for k in range(A,A+B_+1))/math.comb(N1+N2,A+B_)))
# g) first vs last figures of copied rows (Tatishchev rows 9,10)
ro=[r for r in T]; print('g neighbour rows, same last three figures in the same column:',[(i+1,sum(x[1:]==y[1:] for x,y in zip(ro[i][2],ro[i+1][2]))) for i in range(len(ro)-1) if any(x[1:]==y[1:] for x,y in zip(ro[i][2],ro[i+1][2]))])
print('g same, Morkov body',[(i+1,sum(x[1:]==y[1:] for x,y in zip(G[i],G[i+1]))) for i in range(n-1) if any(x[1:]==y[1:] for x,y in zip(G[i],G[i+1]))])
print('g bare rows Tat',[i+1 for i,r in enumerate(T) if r[3]=='-'],'of',len(T))
