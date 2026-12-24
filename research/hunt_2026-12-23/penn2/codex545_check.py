"""Key of 23 Dec 2026 for Codex 545, its decode, and two controls. ? = unit not settled.  python codex545_check.py"""
import numpy as np
from codex545_solve import *
KEY=dict(p.split('=') for p in """05=a 4=i 39=r 53=o 16=e w5=e 61=l 07=n 10=t 88=u 36=c 71=s 06=se 00=to 30=f 56=la 67=di 85=e 03=si 35=p 84=a
60=il 91=con 63=c 37=ne 19=no 75=g 17=s 66=et 70=m 97=al 51=ma 50=de 93=u 87=r 09=d 96=che 65=d 69=del 57=io 01=st 73=do 89=t 77=h 62=ui 82=de 11=per 13=ti 59=in 90=z 2=""".split())
def dec(X,k=KEY): return [k.get(t,'['+t+']') for t in tk(X)]
if __name__=='__main__':
    def sc(us,k):
        d=[k.get(t,'') for t in us]; z=np.array([AL.index(c) for c in ''.join(d)]); return full(z,np.arange(K),LP,K)/max(1,len(z)-4)
    r=np.random.default_rng(0)
    for n,X in(('A 6 Jan 1691',A),('B 22 Oct 1695',B),('C 10 Dec 1695',C)):
        us=tk(X); k=list(KEY); real=sc(us,KEY); per=[]
        v=[KEY[t] for t in k]
        for _ in range(500): per.append(sc(us,dict(zip(k,r.permutation(v)))))
        print(n,'units',len(us),'covered %.0f%%'%(100*np.mean([t in KEY for t in us])),'per char %.2f'%real,'| 500 shuffled keys: best %.2f mean %.2f'%(max(per),np.mean(per))); print(' '.join(u for u in dec(X) if u)); print()
