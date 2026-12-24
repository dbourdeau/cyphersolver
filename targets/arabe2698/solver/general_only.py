"""The solver with the general Arabic model only (no wording from the author's clear pages): the message, and 12 shuffles of its signs."""
import domain as d, random, numpy as np
from concurrent.futures import ProcessPoolExecutor
LP=d.MN.lp.astype(np.float64)
TRUE={l.split('\t')[0]:l.split('\t')[1] for l in open('../key.tsv',encoding='utf8') if l[0]!='#'}
def job(seed):
    S=d.S0
    if seed>=0:
        f=[c for g in S for c in g]; random.Random(seed).shuffle(f); S=d.cut(f)
    return seed,d.solve(S,LP,R=60 if seed<0 else 30)
if __name__=='__main__':
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(job,[-1]+list(range(12))))
    n=sum(len(g) for g in d.S0)
    for s,t,k in R[0][1]:
        print('message',round(s,3),'signs given the key\'s main letter:',sum(k[c]==TRUE[c] for g in d.S0 for c in g),'of',n,t)
    v=sorted(r[1][0][0] for r in R[1:]); print('12 shuffles: best',round(v[-1],3),'mean',round(float(np.mean(v)),3))
