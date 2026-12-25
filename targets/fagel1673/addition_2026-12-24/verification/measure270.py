"""Second test, scan 270-271: its clear copy (272 right, 273 left) was noticed only after the decode had been printed. Same rule, same key, same controls."""
from measure import *
W=[w for w in words('transcription.txt',K,['8563_0270R','8563_0271L','8563_0271R']) if w[1]!='word' and w[2] and len(w[2])>=3]
for cp in 'CE':
    C=clear('copies/clear2_%s.txt'%cp,['8563_0272R','8563_0273L'])
    f=lambda k:lcs([norm(val(k,t,x)) if '?' not in val(k,t,x) else '#' for _,t,x,_,_ in W],C)
    cc=[f(k) for k in keys]; r=f(K); print(cp,'270-271 words>=3',len(W),'found',r,'%.3f'%(r/len(W)),'controls max',max(cc))
