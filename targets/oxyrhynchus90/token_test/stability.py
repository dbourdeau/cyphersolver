import dec
from dec import *
from concurrent.futures import ProcessPoolExecutor
A='ιμιονοτεμειεμουησαπαραλαω';B='ιμονετηεκατηεπαιδιετουσ'
base=dict(cost)
def job(x):
    lam,g,nm,l=x
    dec.LAM=lam;dec.sub=7.5*lam+1.2;dec.opt.clear()
    for (s,t),c in base.items():
        c*=lam
        if s and c<5.2: dec.opt[s].append((t,c))
    f=decode('?'*g+l,K=2);return lam,g,nm,show(f[0],'?'*g+l) if f else None,round(f[0][0]/(g+len(l)),2)
if __name__=='__main__':
    J=[(lam,g,nm,l) for nm,l in(('L1',A),('L1tau',A.replace('μειε','μετε')),('L2',B)) for lam in(.35,.55,.8) for g in(1,2,3)]
    with ProcessPoolExecutor(9) as ex:
        for r in ex.map(job,J): print(*r)
