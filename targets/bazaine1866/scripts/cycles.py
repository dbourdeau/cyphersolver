"""Do the numbers run through the alphabet several times? For K cycles (free cut points) keep the most words in order; compare with shuffles.
Uses only the level-A words of key.tsv. The idea came from looking at the numbers, so the p values are optimistic.
usage: python cycles.py <folder with key.tsv>"""
import random,bisect,time,sys,unicodedata
n_=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower()
inf={'arrivent':'arriver','arrivee':'arriver','pensons':'penser','doit':'devoir','parait':'paraitre','peut':'pouvoir','detaches':'detacher','embarque':'embarquer',"l'evacuation":'evacuation','mexicains':'mexique',"l'empereur maximilien":'maximilien'}
P={}
for l in open(sys.argv[1]+'/key.tsv',encoding='utf8').read().split('\n')[1:]:
    if l:
        g,w,c=l.split('\t')
        if c=='A': P[int(g)]=inf.get(n_(w),n_(w))
def lis(w):
    t=[]
    for x in w:
        i=bisect.bisect_right(t,x)
        if i==len(t): t.append(x)
        else: t[i]=x
    return len(t)
def score(W,K):
    n=len(W); L=[[0]*(n+1) for _ in range(n+1)]
    for i in range(n):
        t=[]
        for j in range(i,n):
            x=W[j]; q=bisect.bisect_right(t,x)
            if q==len(t): t.append(x)
            else: t[q]=x
            L[i][j+1]=len(t)
    b=L[0][:]; out=[b[n]]
    for k in range(2,K+1):
        b=[max(b[i]+L[i][j] for i in range(j+1)) for j in range(n+1)]; out.append(b[n])
    return out
random.seed(5)
for lo,hi in ((0,9999),(0,800),(800,9999),(1200,9999)):
    k=[x for x in sorted(P) if lo<=x<hi]; W=[P[x] for x in k]; r=score(W,6); N=0; ge=[0]*6; t=time.time()
    while N<1500 and time.time()-t<12:
        s=W[:]; random.shuffle(s); q=score(s,6); N+=1
        for i in range(6): ge[i]+=q[i]>=r[i]
    print(lo,hi,'n',len(k),'kept K=1..6',r,'p',[round(g/N,3) for g in ge],'N',N)
