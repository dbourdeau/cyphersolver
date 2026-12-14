import numpy as np
from classify import *
from sklearn.cluster import KMeans
R=tokens('dp4.png',(560,270,1480,2620),'T',25)
feats=[];idx=[]
for li,l in enumerate(R):
    if not l: continue
    for ti,t in enumerate(l):
        feats.append(norm(t['bm']).ravel()); idx.append((li,ti))
F=np.array(feats); print(F.shape)
km=KMeans(27,n_init=10,random_state=0).fit(F)
lab=km.labels_
for li in range(3):
    print(li,[int(lab[i]) for i,(a,b) in enumerate(idx) if a==li])
print('expected line1 (be dergah-i gerdun misal arza kemterin ...): b h d r g a h y g r d w n m s a l ...')
