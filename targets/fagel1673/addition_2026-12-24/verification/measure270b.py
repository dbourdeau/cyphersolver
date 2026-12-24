"""measure270.py with the lines of the clear copy put in page order (copy E had scan 273 first). Written after the first figures were known."""
from measure import *
W=[w for w in words('transcription.txt',K,['8563_0270R','8563_0271L','8563_0271R']) if w[1]!='word' and w[2] and len(w[2])>=3]
for cp in 'CE':
    C=sum((clear('copies/clear2_%s.txt'%cp,[p]) for p in ('8563_0272R','8563_0273L')),[])
    f=lambda k:lcs([norm(val(k,t,x)) if '?' not in val(k,t,x) else '#' for _,t,x,_,_ in W],C)
    cc=[f(k) for k in keys]; r=f(K); print(cp,'270-271, page order: words>=3',len(W),'found',r,'%.3f'%(r/len(W)),'controls max',max(cc))
