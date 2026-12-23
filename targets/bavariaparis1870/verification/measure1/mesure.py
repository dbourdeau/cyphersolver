import re,random,math,sys
from collections import Counter
C=sys.argv[1]
def norm(s):return re.sub('[^a-zäöü]','',s.lower().replace('ß','ss'))
txt=''
for f in('5323.txt','34811.txt'):
    t=open(C+'/'+f,encoding='utf-8').read();t=t[t.index('*** START'):t.index('*** END')];txt+=norm(t)
N=[Counter(txt[i:i+n] for i in range(len(txt)-n+1)) for n in(1,2,3,4)];T=len(txt)
memo={}
def P(c,x):
    if not x:return (N[0][c]+1)/(T+29)
    k=(c,x)
    if k not in memo:
        n=len(x);memo[k]=(N[n][x+c]+5*P(c,x[1:]))/(N[n-1][x]+5)
    return memo[k]
ll={}
def g(c,x):
    k=(c,x)
    if k not in ll:ll[k]=math.log2(P(c,x)/P(c,''))
    return ll[k]
K={int(a):b for a,b in(l.rstrip('\n').split('\t')[:2] for l in open('cle-base.tsv') if l[0].isdigit())}
M={}
for l in open('chiffres.txt'):
    if l[0]=='[':
        n,r=l.split(']');r=re.sub(r'\D','',r);assert len(r)%2==0;M[n[1:]]=[int(r[i:i+2]) for i in range(0,len(r),2)]
def sc(m,K,k):
    s=0;x=''
    for y in m:
        v=K.get((y-10+k)%90+10) if y>9 else None
        if v is None:x='';continue
        if v=='-':continue
        for c in v:s+=g(c,x);x=(x+c)[-3:]
    return s
best=lambda m,K:max((sc(m,K,k),k) for k in range(90))
r=random.Random(1534);ks=sorted(K);W={n:[] for n in M}
o={n:sorted(((sc(m,K,k),k) for k in range(90)),reverse=True)[:3] for n,m in M.items()}
for _ in range(2000):
    v=[K[a] for a in ks];r.shuffle(v);Q=dict(zip(ks,v))
    for n,m in M.items():W[n].append(best(m,Q)[0])
for n,m in M.items():
    w=W[n];s,k=o[n][0]
    print(n,'groupes',len(m),'<10:',sum(y<10 for y in m),'| 3 meilleurs (score,k)',[(round(a,1),b) for a,b in o[n]],'| témoins max %.1f moy %.1f ; >=obs %d/2000'%(max(w),sum(w)/2000,sum(a>=s for a in w)))
    print('  ',' '.join(K.get((y-10+k)%90+10,'<%d>'%((y-10+k)%90+10)) if y>9 else '??' for y in m))
