# how many readings survive? plausible words per code within +-P pages, using the 1806-style headword curve
import sys
from scan import *
import scan2,bisect
L=scan2.leaves('acompletedictio00shergoog')
L=scan2.leaves('10523013bsb')
for P in(0,1,2,4):
    tot=0
    for p,e in C:
        ws=set()
        for q in range(p+10-P,p+11+P):
            if 0<=q<len(L): ws|={w for w in L[q] if F[w]>=3}
        tot+=math.log2(max(1,len(ws)))
    print('page error',P,'mean bits/code',round(tot/len(C),2))
