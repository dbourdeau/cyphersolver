"""Does the chant get covered ONCE by pieces of the lines? Exact optimum (MILP): each sign and each chant letter used at most once;
a piece = consecutive signs equal to consecutive chant letters (bases), at most one slip (align.py's list). Score = signs - 1 per piece."""
import sys,random,numpy as np
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import decode as d
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import coo_matrix
from multiprocessing import Pool
PB=d.PB;n=len(PB)
def solve(lines,slip,show=False):
    off=np.cumsum([0]+[len(l) for l in lines]);N=off[-1];V=[]
    for k,l in enumerate(lines):
        for i in range(len(l)):
            for s in range(n):
                sl=0
                for L in range(1,min(len(l)-i,n-s)+1):
                    a,b=l[i+L-1],PB[s+L-1]
                    if a!=b:
                        sl+=1
                        if (a,b) not in slip or sl>1: break
                    if L>=2: V.append((k,i,L,s,off[k]+i))
    r=[];c=[]
    for j,(k,i,L,s,o) in enumerate(V):
        for t in range(L): r+= [o+t,N+s+t]; c+=[j,j]
    A=coo_matrix((np.ones(len(r)),(r,c)),shape=(N+n,len(V)))
    w=np.array([v[2]-1 for v in V])
    R=milp(-w,constraints=LinearConstraint(A.tocsr(),-np.inf,1),integrality=np.ones(len(V)),bounds=Bounds(0,1),options={'time_limit':20})
    P=[V[j] for j in np.flatnonzero(R.x>.5)]
    return sum(v[2]-1 for v in P),sum(v[2] for v in P),len(P),P
A0={('ሀ','ሰ'),('ሰ','ሀ'),('ሰ','ከ'),('ከ','ሰ')}
rev=[''.join(map(d.base,t[::-1])) for _,t in d.lines()]; fwd=[x[::-1] for x in rev]
W=[w for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'chant.txt'),encoding='utf8') if l[0]!='#' for w in l.split()]
def stats(lines):
    """score, signs, signs in pieces of 3+, whole chant words, lines' neighbouring pieces with the LEFT one 3-20 letters earlier / later"""
    sc,sg,_,P=solve(lines,A0); cov=[0]*n; e=l=i=ww=0
    for v in P: cov[v[3]:v[3]+v[2]]=[1]*v[2]
    for w in W: m=len(d.eth(w)); ww+=all(cov[i:i+m]); i+=m
    for k in range(len(lines)):
        p=sorted(v for v in P if v[0]==k)
        for a,b in zip(p,p[1:]): g=a[3]-b[3]; e+=3<=g<=20; l+=3<=-g-a[2]<=20
    return sc,sg,sum(v[2] for v in P if v[2]>2),ww,e,l
def job(seed):
    g=random.Random(seed);f=list(''.join(rev));g.shuffle(f);q=iter(f)
    return stats([''.join(next(q) for _ in x) for x in rev])
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8'); r=stats(rev)
    print('columns: score, signs, signs in 3+, whole words of',len(W),', left earlier, left later'); print('reversed  ',r); print('as written',stats(fwd))
    with Pool(6) as p: R=np.array(p.map(job,range(200)))
    print('200 shuffles mean',R.mean(0).round(1),'max',R.max(0),'| left earlier >= real:',int((R[:,4]>=r[4]).sum()))
    nm=[a for a,_ in d.lines()]
    for k,i,L,s,o in sorted(solve(rev,A0)[3],key=lambda v:v[3]): print(s,nm[k],i,rev[k][i:i+L],PB[s:s+L])
