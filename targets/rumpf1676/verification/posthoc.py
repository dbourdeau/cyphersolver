"""Not the fixed measure: same glosses of v.24, window widened to the right (12 groups instead of 3) after the score was seen."""
import random,measure_v24 as m
from decode import key
import re,inspect
src=inspect.getsource(m.run).replace('+4)','+13)');ns=dict(vars(m));exec(src,ns);run=ns['run']
random.seed(1)
for f in ('key_K2.tsv','key_K3.tsv'):
    k=key(f);s,t,b=run(k,True);one=[c for c in k if len(k[c])==1];c=[]
    for _ in range(200):
        v=[k[x] for x in one];random.shuffle(v);q=dict(k);q.update(zip(one,v));c.append(run(q))
    print('post hoc',f,'%.3f'%s,'best control %.3f'%max(c),b)
