"""Is the code alphabetical under some simple rule? One-word values of level A. Best |rank corr| over many rules, against shuffled words.
usage: python structure.py <folder with key.tsv>"""
import sys,random,unicodedata,time
n=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
inf={'arrivent':'arriver','arrivee':'arriver','pensons':'penser','doit':'devoir','parait':'paraitre','peut':'pouvoir','detaches':'detacher','embarque':'embarquer',"l'evacuation":'evacuation','mexicains':'mexique',"l'empereur maximilien":'maximilien','terminee':'terminer'}
P={}
for l in open(sys.argv[1]+'/key.tsv',encoding='utf8').read().split('\n')[1:]:
    if l:
        g,w,c=l.split('\t')
        if c=='A' and w not in('il est','que les','gouvernement fédéral'): P[int(g)]=inf.get(n(w),n(w))
K=sorted(P); W=[P[k] for k in K]; print(len(K))
def ranks(x):
    s=sorted(range(len(x)),key=lambda i:x[i]); r=[0]*len(x)
    i=0
    while i<len(s):
        j=i
        while j+1<len(s) and x[s[j+1]]==x[s[i]]: j+=1
        for k in range(i,j+1): r[s[k]]=(i+j)/2
        i=j+1
    m=sum(r)/len(r); v=sum((a-m)**2 for a in r)**.5 or 1
    return [(a-m)/v for a in r]
F={'n':lambda k:k,'rev':lambda k:int(str(k)[::-1]),'rev4':lambda k:int(f'{k:04d}'[::-1]),'swap':lambda k:(k%100)*100+k//100,'digsum':lambda k:sum(map(int,str(k)))}
for m in range(3,1200): F[f'mod{m}']=lambda k,m=m:k%m
for m in range(5,400): F[f'colrow{m}']=lambda k,m=m:(k%m)*10000+k//m
R={f:ranks([F[f](k) for k in K]) for f in F}
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
rw=ranks(W); s=sorted(((abs(dot(r,rw)),dot(r,rw),f) for f,r in R.items()),reverse=True); print(s[:8])
random.seed(3); t=time.time(); M=[]
while len(M)<300 and time.time()-t<35:
    x=W[:]; random.shuffle(x); q=ranks(x); M.append(max(abs(dot(r,q)) for r in R.values()))
print('best real',s[0][0],'shuffles as good',sum(m>=s[0][0] for m in M),'of',len(M))
print(' '.join(f'{k}={P[k]}' for k in K))
