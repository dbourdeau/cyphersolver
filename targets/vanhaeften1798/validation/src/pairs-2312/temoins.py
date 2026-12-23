import sys,random; sys.path.insert(0,'.')
from etend import *
T3=load(a+'table-v3/TABLE-VH-v3.tsv');S3={g:x for g,x in T3.items() if x[1] in('sure','null')}
PC['H']=([t+'0277.txt',t+'0278.txt'],['clair-h1/H.txt'])
PC['N26-milieu']=(['copie-c3/v0085L.txt','copie-c3/v0089R.txt','copie-c2/v0090L.txt'],PC['N26'][1])
n=sys.argv[1]; G,C,B=pieces([n])[n]
def share(T):
    A,_=align(G,C,B,T); X=[x for x in A if T.get(x[0],('',''))[1]=='sure']; return sum(x[3]!='free' for x in X)/len(X),len(X),A[0][1],A[-1][2]
s=share(S3); r=random.Random(1798); cs=[k for k in S3 if S3[k][1]=='sure']; vs=[S3[k][0] for k in cs]; q=[]
for _ in range(200):
    w=vs[:]; r.shuffle(w); T=dict(S3); T.update({k:(v,'sure') for k,v in zip(cs,w)}); q.append(share(T)[0])
print(n,'groupes',len(G),'surs',s[1],f'place {s[0]:.3f} temoins max {max(q):.3f} moy {sum(q)/200:.3f}','etendue',s[2],s[3],'/',len(C))
