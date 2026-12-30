# stricter test: keep V's six dates in their real pattern and slide the pattern through August-October. Usage: wtest2.py <folder>
import warnings;warnings.filterwarnings('ignore')
from wtest import *
g=np.array(good);b=np.array(bad);c=np.concatenate([g,b])-1;sw={s:a for s,a in A.items() if s[:2]=='CH'};m=np.nanmean(list(sw.values()),0)
def f(a,k):return np.nanmean(a[g-1+k])-np.nanmean(a[b-1+k])
K=[k for k in range(-c.min(),N-c.max())];v={k:f(m,k) for k in K};print('Swiss mean: real position %.1f C; %d of %d slid positions as good; best others %s'%(v[0],sum(v[k]>=v[0] for k in K if k),len(K)-1,sorted([(round(float(v[k]),1),k) for k in K if k])[-3:]))
W=np.concatenate([m]);  # wrap-around, every start
r=np.array([np.nanmean(np.roll(m,-k)[g-1])-np.nanmean(np.roll(m,-k)[b-1]) for k in range(N)]);print('wrapping round: %d of %d other positions as good'%((r[1:]>=r[0]).sum(),N-1))
# which word choice does the weather prefer: swap bon and froid etc.
import itertools
al=np.concatenate([g,b])-1;t=sorted(((np.nanmean(m[list(x)])-np.nanmean(m[[y for y in al if y not in x]]),x) for x in itertools.combinations(al,2)),reverse=True);print('of the 15 ways to call two of the six days "bon", the real one ranks',[set(x)==set(g-1) for _,x in t].index(True)+1)
