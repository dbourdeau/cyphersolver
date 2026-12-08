import sys
from lib import *
from al import words
m=loadmap()
n=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 0; b=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
T=toks(n); W=words(n)
lines=collections.OrderedDict()
for i,(t,li) in enumerate(T): lines.setdefault(li,[]).append((i,t))
for li,ts in lines.items():
    i0=ts[0][0]; i1=ts[-1][0]
    if i1<a or i0>b: continue
    w0=int(i0/len(T)*len(W))-3; w1=int((i1+1)/len(T)*len(W))+3
    print(f'{i0:4d}| '+' '.join((f'{t}={m[t] or "_"}' if t in m else t) for _,t in ts))
    print('     > '+' '.join(W[max(0,w0):w1]))
