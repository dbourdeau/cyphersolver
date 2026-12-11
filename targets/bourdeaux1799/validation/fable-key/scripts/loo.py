import sys,pickle
from run import pipeline
from key import *
for X in sys.argv[1:]:
    Ls,K,seed=pipeline((X,),verbose=False)
    OC=[(o.name,o.G,occs(o),o.W) for o in Ls]
    pickle.dump((OC,{c:dict(d) for c,d in seed.items()}),open(f'loo_{X}.pkl','wb'))
    print(X,'ok',flush=True)
