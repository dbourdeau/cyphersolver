import sys,json; sys.path.insert(0,'.')
from anneal import *
from run1g import G
fixed=json.loads(sys.argv[1]); n=int(sys.argv[2]); its=int(sys.argv[3])
res=[]
for s in range(n):
    sc,mp=anneal(G,fixed,iters=its,seed=s); res.append((sc,mp))
res.sort(key=lambda x:-x[0])
for sc,mp in res[:6]:
    print(round(sc,1), show(G,mp))
