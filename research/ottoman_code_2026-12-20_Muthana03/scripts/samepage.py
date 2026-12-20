# Do the two numberings keep the PAGE and renumber only the LINES (any permutation within the page)?
# Then the token mass per page must correlate between H1 and H2.  Also test any cyclic page shift.
from corp import *
import numpy as np, collections, random
def mass(c,conv,types=False):
    m=np.zeros(100)
    for g,n in c.items(): m[int(g[:2]) if conv=='first' else int(g[2:])]+=(1 if types else n)
    return m
c1,c2=counter('H1'),counter('H2')
# drop the mixed telegram 4057 from H1 for this test
c1=collections.Counter(g for k,gs in H['H1'].items() if k!='4057' for g in gs)
rng=np.random.default_rng(0)
for conv1 in ('first','last'):
    for conv2 in ('first','last'):
        a=np.log1p(mass(c1,conv1)); b=np.log1p(mass(c2,conv2))
        cc=np.array([np.corrcoef(a,np.roll(b,-s))[0,1] for s in range(100)])
        null=np.array([np.corrcoef(a,rng.permutation(b))[0,1] for _ in range(5000)])
        print('page=%s/%s: corr at shift 0 = %.3f (null sd %.3f, p=%.3f) ; best cyclic shift %d corr %.3f (p of max over 100 shifts ~ %.3f)'%(conv1,conv2,cc[0],null.std(),(null>=cc[0]).mean(),cc.argmax(),cc.max(),min(1,100*(null>=cc.max()).mean())))
# positive control: H1-1915 vs H1 later, lines permuted arbitrarily within page (page kept)
e=collections.Counter(g for k,gs in H['H1'].items() if T[k]['date']<'1916' for g in gs)
l=collections.Counter(g for k,gs in H['H1'].items() if T[k]['date']>='1916' and k!='4057' for g in gs)
a=np.log1p(mass(e,'first')); b=np.log1p(mass(l,'first'))
null=np.array([np.corrcoef(a,rng.permutation(b))[0,1] for _ in range(5000)])
print('positive control (same numbering, 1915 vs 1916-18): corr %.3f (null sd %.3f)'%(np.corrcoef(a,b)[0,1],null.std()))
