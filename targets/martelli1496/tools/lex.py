import sys,collections,pickle,re
sys.path.insert(0,'C:/Users/dbour/cypher')
from lang import lm
c=collections.Counter()
for f,w in (('it-quattrocento-tuscan.txt',2),('it-renaissance.txt',1),('it-relazioni.txt',1)):
    t=open('C:/Users/dbour/cypher/lang/corpora/'+f,encoding='utf8',errors='ignore').read()
    t=lm.norm(t,'early',spaces=True)
    for x in t.split(): c[x]+=w
pickle.dump(c,open(sys.argv[1],'wb')); print(len(c),c.most_common(15))
