# Is H2 = H1 + constant (ordinary addition mod 10000, or non-carrying digit-wise addition)?
from corp import *
import numpy as np
c1,c2=counter('H1'),counter('H2')
def vec(c):
    v=np.zeros(10000)
    for g,n in c.items(): v[int(g)]=np.log1p(n)
    return v
a,b=vec(c1),vec(c2)
# ordinary mod 10000
X=np.fft.irfft(np.conj(np.fft.rfft(a))*np.fft.rfft(b),n=10000)
print('mod-10000 additive: best c=%d z=%.2f ; second z=%.2f'%(X.argmax(),(X.max()-X.mean())/X.std(),(np.sort(X)[-2]-X.mean())/X.std()))
# non-carrying
A=a.reshape(10,10,10,10); B=b.reshape(10,10,10,10)
Y=np.fft.ifftn(np.conj(np.fft.fftn(A))*np.fft.fftn(B)).real
i=np.unravel_index(Y.argmax(),Y.shape)
print('digit-wise (non-carrying) additive: best key',i,'z=%.2f ; second z=%.2f'%((Y.max()-Y.mean())/Y.std(),(np.sort(Y.ravel())[-2]-Y.mean())/Y.std()))
# positive control: shift H1-late by a key against H1-early
import collections
e=collections.Counter(g for k,gs in H['H1'].items() if T[k]['date']<'1916' for g in gs)
l=collections.Counter(g for k,gs in H['H1'].items() if T[k]['date']>='1916' for g in gs)
l2=collections.Counter()
for g,n in l.items(): l2[''.join(str((int(x)+int(y))%10) for x,y in zip(g,'3917'))]+=n
A=vec(e).reshape(10,10,10,10); B=vec(l2).reshape(10,10,10,10)
Y=np.fft.ifftn(np.conj(np.fft.fftn(A))*np.fft.fftn(B)).real
print('positive control (H1-1915 vs H1-later + key 3917): best',np.unravel_index(Y.argmax(),Y.shape),'z=%.2f'%((Y.max()-Y.mean())/Y.std()))
