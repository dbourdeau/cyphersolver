"""Merge the two cipher copies. A is the base; lines settled for B, or by hand on the image, are listed. ? marks a doubtful number, [...] a cut line end."""
import re
from collections import OrderedDict
def load(ps):
    r=OrderedDict()
    for p in ps:
        for l in open(p):
            if '|' in l:
                a,t=l.rstrip('\n').split('|',1); pg,n=a.rsplit('.',1); r.setdefault(pg.strip(),[]).append((int(n),t.strip()))
    for k in r: r[k].sort()
    return r
A=load(['copies/cipher_A1.txt','copies/cipher_A2.txt']);B=load(['copies/cipher_B1.txt','copies/cipher_B2.txt'])
USE_B={('8564_0352R',5),('8564_0353L',11),('8564_0353L',19),('8564_0354L',2),('8564_0354L',3),('8564_0354L',6),('8564_0354L',15),('8564_0354L',16),('8564_0354L',19),('8564_0354L',20),('8564_0354R',7)}
SET={('8563_0122L',15):'23132327. 312114. 242713. 1527252320271913. 12311928[...]',
 ('8563_0328R',4):'17 30. 27 21 21 24 26 12 18 20? 16 9. 27 18 20.',
 ('8564_0171L',0):'33. 21 22. 11 27 30 15 13 20. 25 18 32. 15 13. 24 18 26 1[...]',
 ('8564_0352R',3):'25272719. 335. 1327. 20312729222719?. 141819282715.',
 ('8564_0353L',9):'241818292427913. 19182924. 13272527191118181528232[...]',
 ('8564_0353L',16):'31212127. 2827. 213119282719. 282327. 14919. 24181829[...]'}
if __name__=='__main__':
    for p in sorted(A):
        for i,(n,t) in enumerate(A[p]):
            s='A'
            if (p,i) in USE_B: t=B[p][i][1]; s='B'
            if (p,i) in SET: t=SET[p,i]; s='image'
            print('%s.%02d|%s'%(p,n,t))
