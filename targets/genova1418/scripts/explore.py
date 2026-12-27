import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
for f in ('A01','B01'):
    R=rows(H/f'copies/exploration/{f}.txt')
    for nm,K in (('K0',K0),('K1',K1)):
        a,b=cover(R,K); print(f,nm,'signs',a,'valued',b,f'{b/a:.3f}')
    show(R,K1)
if len(sys.argv)>1 and 0:
    model()
    for f in ('A01','B01'):
        R=rows(H/f'copies/exploration/{f}.txt')
        for nm,K,k in (('K0',K0,'CV'),('K1',K1,'CVL')):
            s,l,d=stat(R,K,k,100); print(f,nm,round(s,3),l,{x:{y:round(z,3) for y,z in v.items()} for x,v in d.items()})
