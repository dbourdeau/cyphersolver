# accord entre deux copies de nombres, page par page : groupes identiques sans doute, compatibles (? = joker), contraires
import sys,os,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
from collections import defaultdict
def comp(a,b): return len(a)==len(b) and all(x==y or '?' in (x,y) for x,y in zip(a,b))
P=[defaultdict(list),defaultdict(list)]
for k in (0,1):
    for r,ns in nombres(sys.argv[k+1]): P[k][r.split('.')[0]]+=ns
T=[0]*5
print('page\tn1\tn2\tidentiques sans ?\tcompatibles avec ?\tcontraires')
for p in P[0]:
    a,b=P[0][p],P[1][p]
    # alignement global, cout 0/0.4/1
    n,m=len(a),len(b);d=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1):
        for j in range(m+1):
            if i==0 or j==0: d[i][j]=i+j;continue
            c=0 if a[i-1]==b[j-1] and '?' not in a[i-1] else .4 if comp(a[i-1],b[j-1]) else 1
            d[i][j]=min(d[i-1][j-1]+c,d[i-1][j]+1,d[i][j-1]+1)
    i,j=n,m;x=[0,0,0]
    while i and j:
        c=0 if a[i-1]==b[j-1] and '?' not in a[i-1] else .4 if comp(a[i-1],b[j-1]) else 1
        if abs(d[i][j]-d[i-1][j-1]-c)<1e-9: x[[0,.4,1].index(c)]+=1;i-=1;j-=1
        elif d[i][j]==d[i-1][j]+1:i-=1
        else:j-=1
    print(p,n,m,*x,sep='\t'); T=[T[0]+n,T[1]+m]+[T[2+k]+x[k] for k in range(3)]
print('TOTAL',*T,sep='\t'); print('part identique sans ? : %.3f (sur copie 1)'%(T[2]/T[0]))
