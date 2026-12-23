import sys,re,math,random,collections,unicodedata,json
sys.path.insert(0,'scripts')
from cle import load,key
pairs,sfn,corp=sys.argv[1:4]
K,_=key(load(pairs))
runs=[]
for r in open(sfn,encoding='utf-8'):
    if r.startswith('#'): continue
    i,f,ctx,s=r.rstrip('\n').split('\t'); s=s.split()
    if s[0]=='EXCL': continue
    runs.append((i,s))
def norm(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z]','',t.replace('j','i').replace('v','u'))
C=norm(open(corp,encoding='utf-8',errors='replace').read())
tri=collections.Counter(C[i:i+3] for i in range(len(C)-2)); bi=collections.Counter(C[i:i+2] for i in range(len(C)-1))
def score(k):
    t=0;n=0
    for i,s in runs:
        # un signe sans valeur coupe la suite
        for seg in ' '.join(k.get(x,'|') for x in s).split('|'):
            d=norm(seg)
            for j in range(len(d)-2): t+=math.log((tri[d[j:j+3]]+.1)/(bi[d[j:j+2]]+2.6)); n+=1
    return t/n,n
tot=sum(len(s) for _,s in runs); cov=sum(x in K for _,s in runs for x in s)
real,n=score(K)
R=random.Random(20261222); al=[a for a in K if len(K[a])==1]; W=[]
for _ in range(200):
    v=[K[a] for a in al]; R.shuffle(v); k=dict(K); k.update(zip(al,v)); W.append(score(k)[0])
mu=sum(W)/200; sd=(sum((w-mu)**2 for w in W)/199)**.5
# M3
k1,_=key(load(pairs,{'l1','l2','l3','l4','l5','l6'})); T=load(pairs,{'l7','l8','l9'})
def acc(k): 
    a=[(k.get(x)==y) for s,v in T for x,y in zip(s,v)]; return sum(a)/len(a)
al1=[a for a in k1 if len(k1[a])==1]; W3=[]
for _ in range(200):
    v=[k1[a] for a in al1]; R.shuffle(v); k=dict(k1); k.update(zip(al1,v)); W3.append(acc(k))
print(json.dumps(dict(signes=tot,couverts=cov,M1=round(cov/tot,4),trigrammes=n,M2_reel=round(real,3),temoins_moy=round(mu,3),temoins_sd=round(sd,3),temoins_max=round(max(W),3),z=round((real-mu)/sd,2),rang=1+sum(w>=real for w in W),M3=round(acc(k1),3),M3_temoin_max=round(max(W3),3)),indent=1))
