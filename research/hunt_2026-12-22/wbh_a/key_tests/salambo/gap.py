"""Held-order test with one gap: the received stream is brought to the indicator's cell count by inserting
(or deleting) the difference at one point, the best point chosen for each order; the random-order control
gets the same search."""
import sys,os,random,numpy as np
from test import score,load,M
from bank import bank
def fit(ct,o,L,step=2):
    d=L-len(ct); best=-9
    if d==0: return score(M.dec_col(ct,o))
    for p in range(0,len(ct)+1,step):
        w=ct[:p]+'?'*d+ct[p:] if d>0 else ct[:p]+ct[p-d:]
        v=score(M.dec_col(w[:L],o)); best=max(best,v)
    return best
if __name__=='__main__':
    msgs=load(sys.argv[1]); L=dict(a.split('=') for a in sys.argv[2:]); B=bank(); rng=random.Random(2)
    N=int(os.environ.get('N','40'))
    for lab,ct in msgs.items():
        if lab not in L: continue
        n=int(L[lab]); null={}
        for w in sorted({len(o) for o in B.values()}):
            v=[]
            for _ in range(N):
                o=list(range(w)); rng.shuffle(o); v.append(fit(ct,o,n))
            null[w]=max(v)
        res=sorted(((fit(ct,o,n)-null[len(o)],k,len(o)) for k,o in B.items()),reverse=True)
        print(f'{lab}: {len(ct)} letters, {n} cells; best held orders (fit minus max of {N} random orders, same width):',flush=True)
        for d,k,w in res[:3]: print(f'   {d:+.3f} {k} w{w}',flush=True)
