from layout import *
import numpy as np
Q=np.array(list(permutations(range(9))),dtype=np.uint8)
n=np.arange(9)
def permtest(T,M):
    A=np.zeros((len(Q),),dtype=np.int16)
    data=[]; boxes=[]
    # all same-size, same-position windows fully present in every line, both left & right indexed
    for end in ('left','right'):
        Z=T if end=='left' else [t[::-1]for t in T]
        for j in range(23):
            a=np.zeros((9,9),dtype=np.int16)
            used=[Counter()for t in Z]
            for k in range(j,23):
                for i,t in enumerate(Z):
                    y=t[k];used[i][y]+=1
                    a[i]+=np.array([v.count(y)>=used[i][y]for v in M])
                counts=sum(a[i,Q[:,i]]for i in range(9))
                h=np.bincount(counts,minlength=26)
                pvals=np.cumsum(h[::-1])[::-1][counts]
                if not data:mins=pvals
                else:mins=np.minimum(mins,pvals)
                data.append((int(pvals[0]),end,j+1,k+1,int(counts[0]),float(counts.mean())))
    data.sort()
    real=next(i for i in data if i[1:4]==('left',1,4))
    return dict(raw=real,minimum=data[0],cases=len(data),tail_for_observed=int((mins<=real[0]).sum()),tail_for_minimum=int((mins<=mins[0]).sum()),trials=len(Q),top=data[:10])
def constrained(T,M):
    a=np.array(matrix(T,M,overlap))
    r=sum(a[i,Q[:,i]]for i in range(9))
    tests={}
    for name,q in [('same length',(np.array(list(map(len,M)))[Q]==list(map(len,M))).all(1)),
                   ('same edge', (np.array([0]*4+[1]*3+[2]*2)[Q]==[0]*4+[1]*3+[2]*2).all(1)),
                   ('hold first five fixed',(Q[:,:5]==np.arange(5)).all(1)),
                   ('hold last four fixed',(Q[:,5:]==np.arange(5,9)).all(1))]:
        tests[name]=dict(atleast=int((r[q]>=r[0]).sum()),cases=int(q.sum()),mean=float(r[q].mean()),maxscore=int(r[q].max()))
    return tests
if __name__=='__main__':
    data={}
    for ver,T,M in [('photo',p,m),('feuilles',w,m2)]:
        data[ver]=dict(scanning=permtest(T,M),constrained=constrained(T,M))
        print(data[ver],flush=True)
    Path('windows.json').write_text(json.dumps(data,indent=2))
