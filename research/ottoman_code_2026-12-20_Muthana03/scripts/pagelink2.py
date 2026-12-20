# General test: is there ANY page-to-page correspondence (arbitrary page permutation) with a cyclic line shift
# (either direction) between H1 and H2?  Compared with (a) a synthetic positive control built from H1 split by year,
# (b) a null in which the H2 line labels are permuted independently within each page.
from corp import *
import numpy as np, random, collections
from pagelink import xcorr
from scipy.optimize import linear_sum_assignment
def M(cnt,conv):
    m=np.zeros((100,100))
    for g,n in cnt.items():
        p,l=(int(g[:2]),int(g[2:])) if conv=='first' else (int(g[2:]),int(g[:2]))
        m[p,l]+=n
    return np.log1p(m)
def Zmat(A,B):
    best=None
    for rev in (False,True):
        Bx=B[:,::-1] if rev else B
        X=xcorr(A,Bx)
        na=np.linalg.norm(A,axis=1)[:,None,None]+1e-9; nb=np.linalg.norm(Bx,axis=1)[None,:,None]+1e-9
        Z=(X/(na*nb)).max(axis=2)
        best=Z if best is None else np.maximum(best,Z)
    return best
def assign_score(Z):
    r,c=linear_sum_assignment(-Z); return Z[r,c].mean()
rng=np.random.default_rng(1); random.seed(1)
c1,c2=counter('H1'),counter('H2')
print('REAL H1 vs H2: mean correlation of the best page-to-page assignment')
for a in ('first','last'):
    for b in ('first','last'):
        A=M(c1,a); B=M(c2,b)
        real=assign_score(Zmat(A,B))
        null=[]
        for _ in range(20):
            Bn=np.array([rng.permutation(row) for row in B]); null.append(assign_score(Zmat(A,Bn)))
        print('  page=%s(H1)/%s(H2): real %.4f | null (lines permuted within pages) mean %.4f sd %.4f max %.4f'%(a,b,real,np.mean(null),np.std(null),np.max(null)))
print('POSITIVE CONTROL: H1 of 1915 vs H1 of 1916-18 relabelled with a random page permutation + per-page line shift')
a=collections.Counter(g for k,gs in H['H1'].items() if T[k]['date'] and T[k]['date']<'1916' for g in gs)
b=collections.Counter(g for k,gs in H['H1'].items() if T[k]['date'] and T[k]['date']>='1916' for g in gs)
perm=list(range(100)); random.shuffle(perm); sh=[random.randrange(100) for _ in range(100)]
b2=collections.Counter()
for g,n in b.items():
    p,l=int(g[:2]),int(g[2:]); b2['%02d%02d'%(perm[p],(l+sh[p])%100)]+=n
A=M(a,'first'); B=M(b2,'first'); Z=Zmat(A,B)
r,c=linear_sum_assignment(-Z)
null=[]
for _ in range(20):
    Bn=np.array([rng.permutation(row) for row in B]); null.append(assign_score(Zmat(A,Bn)))
print('  tokens %d / %d ; assignment mean %.4f | null mean %.4f sd %.4f ; pages correctly matched %d/100'%(sum(a.values()),sum(b.values()),Z[r,c].mean(),np.mean(null),np.std(null),sum(perm[i]==c[i] for i in range(100))))
