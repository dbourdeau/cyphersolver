# Post hoc 2: exploratory. Cross-letter test, whole-word and single-letter scores, list of repeats, model fit.
import sys,math
W=sys.argv[1]; src=open(W+'/protocole/tests.py',encoding='utf8').read().split("for k,f in F.items():")
a=src[0]; b=src[1]; exec(a+b[b.index('# artificial codes'):b.index('for q in(0,.5):')])
Tg=[norm(r[3]) if r[3]!='-' else '' for r in T]; TG=[r[2] for r in T]
tb=[i for i in range(len(T)) if Tg[i]]
pos=defaultdict(list)
for i,r in enumerate(G):
    for j,g in enumerate(r): pos[g].append(('M%d.%d/%d'%(i+1,j+1,len(r)),gl[i]))
for i,r in enumerate(TG):
    for j,g in enumerate(r): pos[g].append(('T%d.%d'%(i+1,j+1),Tg[i] or '(bare)'))
for g,v in sorted(pos.items(),key=lambda x:-len(x[1])):
    if len(v)>=3: print(g,' | '.join(x+' '+y for x,y in v))
def words(s): return frozenset(s.split())
def big(s): s=' '+s+' '; return frozenset(s[i:i+2] for i in range(len(s)-1))
for nm,fe in(('trigram',tri),('words',words),('bigram',big)):
    # inside Morkov
    t=[fe(x) for x in gl]; S=[[jac(p,q) for q in t] for p in t]; r=T1(G,S,F['whole'],2000,R); print('inside',nm,'obs %.4f mean %.4f p %.3f'%(r[1],r[2],r[4]))
    g=synth(0,R); r=T1(g,S,F['whole'],300,R); print('   artificial code: obs %.4f'%r[1])
    # across letters, glossed rows only
    u=[fe(Tg[i]) for i in tb]; P=[(x,y) for x in range(n) for y in range(len(tb)) for _ in range(len(set(G[x])&set(TG[tb[y]])))]
    st=lambda o:sum(jac(t[o[x]],u[y]) for x,y in P)/len(P)
    ob=st(range(n)); z=[]
    for _ in range(2000): o=list(range(n)); R.shuffle(o); z.append(st(o))
    print('across',nm,'pairs',len(P),'obs %.4f mean %.4f p %.3f'%(ob,sum(z)/2000,(1+sum(q>=ob for q in z))/2001))
# columns of the frequent groups
c=Counter(g for r in G for g in r); 
rep={g for g in c if c[g]>1}
cols=Counter(); tot=Counter()
for r in G:
    for j,g in enumerate(r): tot[j+1]+=1; cols[j+1]+=g in rep
print('share of repeated groups by column',{j:'%d/%d'%(cols[j],tot[j]) for j in sorted(tot)})
# best consistent substring for groups seen 3+ times v shuffled glosses
def lcs_all(L):
    s=min(L,key=len)
    for k in range(len(s),0,-1):
        for i in range(len(s)-k+1):
            if all(s[i:i+k] in x for x in L): return k,s[i:i+k]
    return 0,''
def score(o): return [lcs_all([' '+gl[o[i]]+' ' for i in range(n) if g in G[i]]) for g in c if len([1 for r in G if g in r])>=2]
ob=score(range(n)); z=[]
for _ in range(500): o=list(range(n)); R.shuffle(o); z.append(sum(k for k,_ in score(o))/len(ob))
m=sum(k for k,_ in ob)/len(ob); print('longest common substring, groups in 2+ rows:',len(ob),'mean %.3f shuffles %.3f p %.3f'%(m,sum(z)/500,(1+sum(q>=m for q in z))/501))
G0=G; g=synth(0,R); c2=Counter(x for r in g for x in r); v=[lcs_all([' '+gl[i]+' ' for i in range(n) if x in g[i]]) for x in c2 if len([1 for r in g if x in r])>=2]; print('   artificial code: %.3f'%(sum(k for k,_ in v)/len(v)))
