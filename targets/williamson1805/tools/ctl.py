import scan,scan2,scan3,random
from scan import *
import sys
for i in ['acompletedictio00unkngoog','bim_eighteenth-century_a-complete-dictionary-of_sheridan-thomas_1789','10523013bsb','completedictiona02sheriala']:
    L=scan2.leaves(i);random.seed(1);P=[]
    for _ in range(400):
        q=random.randrange(30,len(L)-20)
        for j,w in enumerate(L[q]):pass
        o=[j+1 for j,w in enumerate(L[q]) if lf(w)>1.9]
        if o:P.append((q-10,max(1,random.choice(o)+random.choice([-2,-1,0,1,2])) ))
    scan3.C=P[:62];print('control',scan3.run3(i))
