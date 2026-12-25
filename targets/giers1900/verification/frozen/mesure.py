# UNE mesure : 120 lettres tenues a l'ecart, phase fixee (138+2)%4=0
import random,sys;from cle import *;from math import log
from collections import Counter
S=sys.argv[1]+'/';sym=open(S+'symD.txt').read();t=''.join(sym[b] for b in open(S+'lmD.bin','rb').read())
G=[Counter(t[i:i+o] for i in range(len(t)-o+1)) for o in range(1,6)];N=len(t)
def pr(g):
    p=1/27
    for o in range(1,len(g)+1):
        k=(1,1,3,6,8)[o-1];cx=N if o==1 else G[o-2][g[:o-1]];p=(G[o-1][g]+k*p)/(cx+k)
    return p
def score(x): return sum(log(pr(x[i:i+5])) for i in range(len(x)-4))/(len(x)-4)
h=open('tenu-a-l-ecart.txt').read().split()[2];PH=(138+2)%4
r=dec(h,PH);s=score(r);random.seed(20261224)
tx=[]
for _ in range(200):
    q=[list(h[i::4]) for i in range(4)]
    for z in q: random.shuffle(z)
    tx.append(score(dec(''.join(q[i%4][i//4] for i in range(len(h))),PH)))
ky=[]
for _ in range(200):
    K=[random.sample(CYR,26) for _ in range(4)]
    ky.append(score(''.join(K[i%4][LAT.index(c)] for i,c in enumerate(h))))
import cle
sh=[]
for _ in range(200):
    cle.SH=tuple(random.sample(range(26),4));sh.append(score(cle.dec(h,PH)))
print('score cle',round(s,3));print('max textes melanges',round(max(tx),3),'max cles melangees',round(max(ky),3),'max decalages au hasard',round(max(sh),3));print(r)
