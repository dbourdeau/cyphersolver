import random,sys
from collections import defaultdict
R=[l.split('\t') for l in open(sys.argv[1],encoding='utf8').read().splitlines() if l and l[0]!='#']
S=[];cnt=defaultdict(int)
for p,w,g,t in R:
    g,t=g.split(),t.split(); assert len(g)==len(t),(p,w,len(g),len(t))
    for i,(a,b) in enumerate(zip(g,t)):
        S.append((cnt[p],i,a,b)); cnt[p]+=1
S=[x for x in S if x[3]!='?']; print('lettres glosees utiles',len(S))
L=[x[3] for x in S]
f=defaultdict(int)
for x in L:f[x]+=1
N=len(L); p0=sum(v*(v-1) for v in f.values())/(N*(N-1)); print('p hasard',round(p0,4))
P={}
for reset in (0,1):
    for per in range(1,31):
        d=defaultdict(list)
        for i,x in enumerate(S): d[(x[reset]%per,x[2])].append(i)
        P[(reset,per)]=[(a,b) for v in d.values() for j,a in enumerate(v) for b in v[j+1:]]
def z(L,k):
    q=P[k]
    if len(q)<5: return -9,0
    h=sum(L[a]==L[b] for a,b in q)/len(q); return (h-p0)/((p0*(1-p0)/len(q))**.5),h
r=sorted(((z(L,k),k,len(P[k])) for k in P),reverse=True)
for x in r[:10]: print('remise',('passage','mot')[x[1][0]],'P',x[1][1],'z',round(x[0][0],2),'part',round(x[0][1],3),'paires',x[2])
print('P=1',z(L,(0,1)),len(P[(0,1)]))
random.seed(2512); m=[]
for _ in range(200):
    M=L[:];random.shuffle(M);m.append(max(z(M,k)[0] for k in P))
print('temoins max z',round(max(m),2),'moy',round(sum(m)/200,2))
