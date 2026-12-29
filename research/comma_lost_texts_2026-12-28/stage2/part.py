from rd import *
# part.py <shelf tail> <from block> <to block> [chars per block]
t,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);n=int(sys.argv[4]) if len(sys.argv)>4 else 4000
i=[k for k,x in enumerate(ms) if (x['ms'] or '').endswith(t)][0];print(ms[i]['ms'],ms[i]['nb'],ms[i]['pages'],ms[i]['man'],rec(i).get('scopecontent'))
import numpy as np
for s in np.arange(a,b,1):
    q,o=raw(i,int(s*4000),int(s*4000)+n);print(f'[{s} line {q}]',' '.join(o))
