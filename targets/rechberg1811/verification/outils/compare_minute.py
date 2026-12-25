import re,sys,os,random
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
from decode import x,ok,K
from cetto_apprendre import norm
t='';p=None
for l in open(D+'/../copies/K1-clair.txt',encoding='utf8'):
    l=l.strip()
    if l[:1]=='@': p=l[1:];continue
    if p in('012R','013L') and l and l[0]!='#': t+=re.sub(r'\[barre[^\]]*\]','',l).replace('^','')+' '
T=re.sub('[^a-z0-9]','',norm(t))
G=[g for k,(p,i,g) in enumerate(x) if k in ok and p in('010R','011L','011R','012L')]
def lcs(key):
    s=[key[g] for g in G if g in key and len(key[g])>=3];n=len(T)
    # meilleur nombre de valeurs placees dans l'ordre sans recouvrement ; best[j]=max avec fin<=j
    best=[0]*(n+1)
    for v in s:
        new=best[:];i=T.find(v)
        while i>=0:
            e=i+len(v)
            if best[i]+1>new[e]: new[e]=best[i]+1
            i=T.find(v,i+1)
        for j in range(1,n+1):
            if new[j-1]>new[j]: new[j]=new[j-1]
        best=new
    return best[n],len(s)
A={g:v for g,(q,v) in K.items() if q=='A' and v}
a,n=lcs(A);R=random.Random(1811);gs=sorted(A);v=[A[g] for g in gs];P=[]
for _ in range(200): R.shuffle(v);u,m=lcs(dict(zip(gs,v)));P.append(u/m)
print(f'depeche du 11 janvier, valeurs A de 3 lettres et plus : {a}/{n} = {a/n:.3f} dans l ordre de la minute ; temoins max {max(P):.3f} moyenne {sum(P)/200:.3f}')
