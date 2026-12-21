import sys;sys.path.insert(0,'.')
from load import load
import collections
for d in ['57','94']:
    g=[x[1] for x in load(d) if x[1]!='-']
    for n in (5,4,3,2):
        c=collections.Counter(tuple(g[i:i+n]) for i in range(len(g)-n+1))
        print(d,n,[ (' '.join(k),v) for k,v in c.most_common(40) if v>1])
