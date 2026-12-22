import json,random
from mesure import T,K,tab,n,place,score
from collections import defaultdict
p=T['1704_v404'];g=p['g'].split();words=p['clair'].split();obs=score(g,tab,n(p['clair']));o=obs[0]/obs[1]
print('B observe %d/%d = %.3f'%(obs[0],obs[1],o),'groupes',len(g))
r=random.Random(40401);w=[]
vals=[n(tab[x]) for x in g if x in tab]
for _ in range(5000):
    q=words[:];r.shuffle(q);w.append(place(vals,n(''.join(q)))/len(vals))
def rep(l,w):print(l,'moy %.3f max %.3f >=obs %d/5000 p=%.4f'%(sum(w)/len(w),max(w),sum(x>=o for x in w),(1+sum(x>=o for x in w))/(len(w)+1)))
rep('B1 mots du clair permutes',w)
r=random.Random(40402);ks=sorted(tab);w=[];c=n(p['clair'])
for _ in range(5000):
    v=[tab[k] for k in ks];r.shuffle(v);a,b=score(g,dict(zip(ks,v)),c);w.append(a/b)
rep('B2 valeurs permutees',w)
nums=[int(k) for k in ks];V=[n(tab[k]) for k in ks];L=len(V)
order={v:i for i,v in enumerate(sorted(set(V)))};MM=(10,20,25,40,50,100)
sg=lambda d:(d>0)-(d<0)
pairs=[(i,j) for i in range(L) for j in range(i)]
S0=[sg(nums[i]-nums[j]) for i,j in pairs];SM=[[sg(nums[i]%m-nums[j]%m) for i,j in pairs] for m in MM]
hund=[(i,j) for i,j in pairs if nums[i]//100==nums[j]//100]
def stats(v):
    rk=[order[x] for x in v];E=[sg(rk[i]-rk[j]) for i,j in pairs]
    def tau(X):
        s=sum(a*b for a,b in zip(X,E));t=sum(1 for a,b in zip(X,E) if a and b);return s/t
    t1=tau(S0);t2=sum(v[i][0]==v[i+1][0] for i in range(L-1))/(L-1)
    c=[sg(rk[i]-rk[j]) for i,j in hund if rk[i]!=rk[j]];t3=sum(c)/len(c)
    t4=sum(v[i][0]==v[j][0] for i,j in hund)/len(hund);t5=max(abs(tau(X)) for X in SM)
    return [abs(t1),t2,abs(t3),t4,t5],(t1,t3)
N=5000;r=random.Random(40403);O,si=stats(V)
r2=random.Random(40404);bl=defaultdict(int)
for x in nums:bl[x//50]+=1
B=sorted(bl);sv=sorted(V);perm=B[:];r2.shuffle(perm);cut={};k=0
for b in perm:cut[b]=sv[k:k+bl[b]];k+=bl[b]
P,_=stats([x for b in B for x in cut[b]])
cnt=[0]*5;cp=[0]*5;mean=[0]*5
for _ in range(N):
    q=V[:];r.shuffle(q);s,_=stats(q)
    for i in range(5):cnt[i]+=s[i]>=O[i]-1e-12;cp[i]+=s[i]>=P[i]-1e-12;mean[i]+=s[i]/N
print('C entrees',L,'paires de meme centaine',len(hund),'signes T1 %.3f T3 %.3f'%si)
for i,t in enumerate(('T1 |tau| global','T2 voisins meme initiale','T3 |concordance| centaine','T4 meme initiale centaine','T5 max|tau| mod m')):
    print(t,'obs %.3f temoins moy %.3f p=%.4f | temoin positif %.3f p=%.4f'%(O[i],mean[i],(1+cnt[i])/(N+1),P[i],(1+cp[i])/(N+1)))
g=T['1704_v172']['g'].split();cov=[x for x in g if x in tab]
print('v172 groupes',len(g),'distincts',len(set(g)),'couverts',len(cov),'S',sum(x in K['S'] for x in cov),'P',sum(x in K['P'] for x in cov),'distincts couverts',len(set(cov)))
print('S:',' '.join(sorted({x for x in cov if x in K['S']})));print('P:',' '.join(sorted({x for x in cov if x in K['P']})))
