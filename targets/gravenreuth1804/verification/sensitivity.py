# descriptive, after the measurement: H1 without the six groups of "M. Rumbold", whose sequence on image 255 had helped to read a blurred line of no 10
import random
from measure import *
X={'2448','2705','2275','2674','2942','3362'}
T,occ=load('data/n11.txt');K={g:v for g,(q,v) in key.items() if q=='A' and g not in X}
s=score(T,occ,K);rnd=random.Random(777);ks=sorted(K);w=[]
for _ in range(200):
    vs=[K[k] for k in ks];rnd.shuffle(vs);w.append(score(T,occ,dict(zip(ks,vs))))
print(f'A without the six groups: covered {sum(g in K for g,_ in occ)}, score {s:.3f}, best control {max(w):.3f}')
