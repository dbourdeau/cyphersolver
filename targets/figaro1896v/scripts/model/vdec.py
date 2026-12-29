# V's ads through the joint method. arg1: F = only firm words given, H = hand dictionary NEW given for families in arg3
from vlib import *
from joint2 import decode,tally
mode,seed=sys.argv[1],int(sys.argv[2]);t=time.time()
FIRM=dict(erzo='reçu',ezi='pas',driko='suis',drilo='es')
kn={}
for x in ads:
    for w in x:
        b=base(w);kn[w]=b if b is not None else FIRM.get(w)
clear={w for x in ads for w in x if base(w)==w}
v,n=decode(ads,kn,clear,LAM=.7,restarts=3,sweeps=6,mx=8,seed=seed);json.dump({w:q for w,q in v.items()},open('vd_%s%d.json'%(mode,seed),'w',encoding='utf-8'),ensure_ascii=False);print('%.0fs'%(time.time()-t))
