import sys
from lib import *
m=loadmap()
for n in sys.argv[1:] or ['N59','N60','N62']:
    print('=====',n)
    cur=None;buf=[]
    for t,li in toks(n):
        if li!=cur:
            if buf: print(' '.join(buf))
            buf=[];cur=li
        buf.append(m[t] if t in m and m[t]!='' else ('_' if t in m else f'[{t}]'))
    print(' '.join(buf))
