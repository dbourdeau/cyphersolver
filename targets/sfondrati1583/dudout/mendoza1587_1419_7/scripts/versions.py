"""Agreement of the two exemplars, sign by sign, no key (PROTOCOL.md). Old copy of 1419,5 (old sheet) against new copy of 1419,7."""
import sys,random; sys.path.insert(0,__file__.rsplit('/',1)[0])
from klib import *
from diff import key
from portion import held
def flat(R): return [(a,key(t)) for a,ts in R for t in ts if t]
def bs(t):
    b,r,a=split(t) or (t,'','')
    if len(b)>1 and b[-1]=='e' and b[:-1].isdigit(): b,r=b[:-1],'e'+r
    return b,r
def align(x,y):
    n,m=len(x),len(y); bx=[bs(t)[0] for t in x]; by=[bs(t)[0] for t in y]; G=.6
    D=[[j*G for j in range(m+1)]]; B=[[2]*(m+1)]
    for i in range(1,n+1):
        p=D[-1]; r=[i*G]; b=[1]
        for j in range(1,m+1):
            c=p[j-1]+(0 if x[i-1]==y[j-1] else .4 if bx[i-1]==by[j-1] else 1.0); k=0
            if p[j]+G<c: c=p[j]+G; k=1
            if r[j-1]+G<c: c=r[j-1]+G; k=2
            r.append(c); b.append(k)
        D.append(r); B.append(b)
    i,j=n,m; P=[]
    while i or j:
        k=B[i][j] if i and j else (1 if i else 2)
        if k==0: i-=1; j-=1; P.append((i,j))
        elif k==1: i-=1; P.append((i,None))
        else: j-=1; P.append((None,j))
    return P[::-1]
def stat(P,x,y):
    q=[(x[i],y[j]) for i,j in P if i is not None and j is not None]
    return len(q),sum(a==b for a,b in q),sum(bs(a)==bs(b) for a,b in q),sum(bs(a)[0]==bs(b)[0] for a,b in q)
if __name__=='__main__':
    out=H/'VERSIONS.txt'; assert not out.exists()
    A=flat(rows(H/'old/old_ab.txt'))+flat(rows(H/'old/old_cd.txt')); N=rows(H/'copies/final.txt'); C=flat(N); h=len(flat(held(N)))
    x=[t for _,t in A]; y=[t for _,t in C]; P=align(x,y); o=['# 1419,5 (old copy, old sheet) against 1419,7 (new copy), no key',f'signs 1419,5: {len(x)}; 1419,7: {len(y)}']
    for nm,Q in (('whole letter',P),('held-out portion',[p for p in P if p[1] is not None and p[1]<h]),('rest',[p for p in P if p[1] is not None and p[1]>=h])):
        n,e,r,b=stat(Q,x,y); o.append(f'{nm}: facing pairs {n}; same token {e} ({100*e/n:.1f} %); same base and right mark {r} ({100*r/n:.1f} %); same base {b} ({100*b/n:.1f} %)')
    o.append(f'without partner: {sum(j is None for i,j in P)} in 1419,5, {sum(i is None for i,j in P)} in 1419,7')
    rng=random.Random(1587); c=[]
    for _ in range(20):
        z=y[:]; rng.shuffle(z); n,e,r,b=stat(align(x,z),x,z); c.append(100*e/n)
    o.append(f'same alignment, signs of 1419,7 in random order, 20 draws: same token at most {max(c):.1f} %')
    c=Counter(bs(y[j])[0] if j is not None else '(nothing)' for i,j in P if i is not None and bs(x[i])[0]=='23')
    o.append('old copy has base 23, facing base in the new copy: '+', '.join(f'{k} {v}' for k,v in c.most_common()))
    c=Counter((bs(x[i])[0],bs(y[j])[0]) for i,j in P if i is not None and j is not None and bs(x[i])[0]!=bs(y[j])[0])
    o.append('most frequent changes of base (1419,5 > 1419,7): '+', '.join(f'{a}>{b} {v}' for (a,b),v in c.most_common(20)))
    o.append('## alignment (1419,5 | 1419,7), differences only')
    for i,j in P:
        if i is None or j is None or x[i]!=y[j]: o.append(f"{A[i][0] if i is not None else '-':4s} {x[i] if i is not None else '-':8s} | {C[j][0] if j is not None else '-':4s} {y[j] if j is not None else '-'}")
    out.write_text('\n'.join(o)+'\n'); print('\n'.join(o[:o.index('## alignment (1419,5 | 1419,7), differences only')]))
