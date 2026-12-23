import re,random,collections,unicodedata,sys,os
d=os.path.dirname(os.path.abspath(__file__))
def rd(f): return [t.split('=') for t in open(os.path.join(d,f)).read().split()]
def n(s):
    s=unicodedata.normalize('NFD',s.lower()); s=re.sub('[^a-z]','',s).replace('j','i').replace('y','i').replace('v','u')
    return s[:-1]+'s' if s.endswith('x') else s
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
A=rd('A-219r-220r.txt');B=rd('B-216v-217v.txt')
c=collections.OrderedDict()
for k,v in A:
    if v!='?': c.setdefault(k,collections.Counter())[v]+=1
K={k:v.most_common(1)[0][0] for k,v in c.items()}
G=[(k.strip(';'),v) for k,v in B if v!='?']; C=[(k,v) for k,v in G if k in K]
def sc(K):
    L=T=0
    for k,v in C:
        a,b=n(K[k]),n(v);m=max(len(a),len(b));L+=m-lev(a,b);T+=m
    return L/T
s=sc(K);r=random.Random(717);w=[]
for _ in range(200):
    v=list(K.values());r.shuffle(v);w.append(sc(dict(zip(K,v))))
print('cles',len(K),'gloses',len(G),'couverts',len(C),'score %.3f'%s,'temoin max %.3f moy %.3f'%(max(w),sum(w)/200))
print([(k,K[k],v) for k,v in C if n(K[k])!=n(v)])
