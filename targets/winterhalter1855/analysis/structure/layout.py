"""Item 1040. Rebuild the statistics with python3 layout.py from this directory."""
from pathlib import Path
from itertools import permutations, product, combinations
import math
from collections import Counter
import json
def read(n):return [list(map(int,l.split())) for l in Path(n+'.txt').read_text().splitlines() if l.strip()]
def fmt(a):return ' '.join(f'{x:02}' for x in a)
p=read('bas-photo');m=read('marges-photo');w=read('wff');m2=read('marges')
labels='1a 1b 1c 1d 2a 2b 2c 3a 3b'.split()
def pts(a):return a//10%3
def permstats(matrix):
    # Exact random reassignment of nine complete margin labels to the nine starts.
    obs=sum(row[i] for i,row in enumerate(matrix))
    hist=Counter(sum(r[x] for x,r in zip(q,matrix)) for q in permutations(range(9)))
    return dict(observed=obs,maximum=max(hist),mean=sum(k*n for k,n in hist.items())/math.factorial(9),tail=sum(n for k,n in hist.items() if k>=obs),total=sum(hist.values()),maxcount=hist[max(hist)],hist=dict(sorted(hist.items())))
def polynomial(A):
    r=[1]
    for v in A:
        z=[0]*(len(r)+max(v))
        for t,c in Counter(v).items():
            for i,n in enumerate(r):z[t+i]+=c*n
        r=z
    d=sum(v[0] for v in A)
    return dict(observed=d,tail=sum(r[d:]),total=sum(r),p=sum(r[d:])/sum(r))
def rot(t):return [t[i:]+t[:i]for i in range(len(t))]
def lcs(t,v):
    a=[0]*(len(v)+1)
    for x in t:
        b=[0]
        for j,y in enumerate(v):b.append(max(b[-1],a[j+1],a[j]+(x==y)))
        a=b
    return a[-1]
def matrix(p,m,test):return [[test(t,v) for v in m]for t in p]
def variants():
    for x,y,z,d in product([0,1],repeat=4):
        T=[t[:] for t in (p,w)[x]]
        M=(m,m2)[y]
        if z:T[7][6:8]=[13,3]
        if d:T[7][20]=3
        yield T,M
def exact(t,v):return int(t[1:1+len(v)]==v)
def overlap(t,v):return sum((Counter(t[:4])&Counter(v)).values())
def aligned(t,v):return sum(x==y for x,y in zip(t[1:],v))
def best(t,v):return max(sum(x==y for x,y in zip(t[offset:],u)) for u in (v,v[::-1]) for offset in range(5-len(v)))
def longest(t,v):return max(lcs(t[:4],u)for u in(v,v[::-1]))
def full(t,v):return int(best(t,v)==len(v))
def metrics(T,M):
    A={}
    for test in (exact,aligned,overlap,longest,best,full):
        a=matrix(T,M,test)
        A[test.__name__]=dict(matrix=a,perm=permstats(a),rot=polynomial([[test(q,s)for q in rot(t)]for t,s in zip(T,M)]))
    return A
if __name__=='__main__':
    data={}
    for version,T,M in [('photo',p,m),('feuilles',w,m2)]:
        print(version)
        D=data[version]=metrics(T,M)
        for k,r in D.items():
            f=r['perm']
            print(k,*[r['matrix'][j][j] for j in range(9)],'sum',f['observed'],'mean',round(f['mean'],3),'perm',f['tail'],f['total'],'rot',r['rot']['p'])
        print('Matrix of multiset intersections in first four signs')
        for s,a,t,v in zip(labels,D['overlap']['matrix'],T,M):print(s,*a,' | ',fmt(t[:4]),'   ',fmt(v))
        if version=='photo':
            for test in (best,longest,full):
                a=D[test.__name__]['matrix']
                mx=D[test.__name__]['perm']['maximum']
                solutions=[q for q in permutations(range(9)) if sum(r[x]for x,r in zip(q,a))==mx]
                print(test.__name__,mx,len(solutions),[[labels[q[i]] for i in range(9)]for q in solutions[:1]])
        for desc,f in [('dots',lambda t:sum(pts(x)==2 for x in t[:4])),('types',lambda t:sum(x in sum(M,[])for x in t[:4]))]:
            print(desc,polynomial([[f(q) for q in rot(t)]for t in T]))
        print('4+4',sum([t[:4] for t in T],[]))
    for T,M in variants():
        assert [f(t,v)for t,v in zip(T,M)for f in (exact,aligned,overlap,best,longest,full)]==[f(t,v)for t,v in zip(p,M)for f in (exact,aligned,overlap,best,longest,full)]
    Path('layout.json').write_text(json.dumps(data,indent=2))
