from windows import *
from collections import Counter
def summarize(T,V):
    def one(name,exclude=frozenset(),removed=None,k=4):
        seq=[j for j in range(9) if j!=removed]
        a=np.array([[sum((Counter(T[i][:k])&Counter(x for x in V[j]if x not in exclude)).values()) for j in seq]for i in seq])
        q=Q if removed==None else Q[Q[:,8]==8,:8]
        ss=sum(a[i,q[:,i]]for i in range(len(seq)))
        return dict(tag=name,observed=int(ss[0]),mean=float(ss.mean()),tail=int((ss>=ss[0]).sum()),total=len(ss),best=int(ss.max()),best_orders=[[labels[seq[v]]for v in row]for row in q[ss==ss.max()][:10]])
    a=[one('base'),one('without top three',set([22,23,52]))]
    a.extend(one('without '+labels[i],removed=i)for i in range(9))
    return a
if __name__=='__main__':
    data=[summarize(p,m),summarize(w,m2)]
    for h in data[:1]:
        for r in h: print(r['tag'],r['observed'],round(r['mean'],3),r['tail'],r['total'])
        print(h[0]['best_orders'])
    Path('robust.json').write_text(json.dumps(data,indent=2))
