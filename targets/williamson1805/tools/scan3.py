# page-level first-letter sanity plus score using fractional position; no minimum count filter
import scan2
from scan2 import *
def run3(i):
    try:
        L=scan2.leaves(i);n=len(L);S=[]
        med=sorted(len(x) for x in L)[n//2]
        for k in range(-10,75):
            s=c=0
            for p,e in C:
                q=p+k
                if 0<=q<n and len(L[q])>=12:
                    h=L[q];j=min(e,len(h)-1) if len(h)>=30 else int(e/56*len(h))
                    s+=max(map(lf,h[max(0,j-4):j+3]));c+=1
            S.append((s/c if c>=35 else 0,k,c))
        g=[x[0] for x in S if x[0]]
        if len(g)<10:return(0,i,n,med)
        mu=sum(g)/len(g);sd=(sum((x-mu)**2 for x in g)/len(g))**.5;b=max(S)
        return((b[0]-mu)/sd,i,n,med,[round(x,2) for x in b])
    except Exception as e:return(-1,i,0,str(e)[:40])
if __name__=='__main__':
    ids=[eval(l)[1] for l in open('scan2.out')]
    R=[run3(i) for i in ids]
    for r in sorted(R,key=lambda r:-r[0])[:30]:print(r)
    z=[r for r in R if r[0]==0];print(len(z))
    for r in z:
        if r[3]>20:print('few',r)
