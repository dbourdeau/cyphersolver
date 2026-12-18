"""Tests of short identifiers that do not require any proposed plaintext."""
from data import *
from math import comb
from fractions import Fraction
from itertools import permutations
def overlap(r,v):return sum((Counter(r)&Counter(v)).values())
def orient(c,z):
    # grid slots and chevrons in reading order. Rotate clockwise then mirror on a vertical axis.
    xyz=[(-1,-1),(0,-1),(1,-1),(-1,0),(0,0),(1,0),(-1,1),(0,1),(1,1),(2,0),(0,2),(-2,0),(0,-2)]
    x,y=xyz[shape(c)]
    for _ in range(z%4):x,y=-y,x
    return token(xyz.index((-x if z>=4 else x,y)),dot(c))
def subseq(r,t):
    b=iter(r);return all(x in b for x in t)
def initials(r,v,w):
    # First sign and the starts after the n-1 widest visual breaks, with two offsets.
    # Treat a tie in gap size in favour of the earlier gap.
    return [[r[k]]+[r[j+1]for j in sorted(sorted(range(k,len(r)-1),key=lambda j:-w[j])[:len(v)-1])]for k in (0,1)]
def scores(t,m):
    ink=json.loads(Path('ink.json').read_text())['rows']
    def reports(i,v):
        r=t[i];q=r[:4];vv=(v,v[::-1])
        return dict(head=overlap(q,v),first3=overlap(r[:3],v),shape=overlap(list(map(shape,q)),list(map(shape,v))),
            dots=overlap(list(map(dot,q)),list(map(dot,v))),
            linear=int(any(q[j:j+len(v)]==v for j in range(5-len(v)))),
            forward_backward=int(any(q[j:j+len(v)] in vv for j in range(5-len(v)))),
            ordered_gap=int(any(subseq(q,u) for u in vv)),
            longest=int(any(subseq(r,u)for u in vv)),
            spacing=int(any(a in vv for a in initials(r,v,ink[i]['blank']))),
            all_in_any_order=int(overlap(r,v)==len(v)))
    s=[[reports(i,v)for v in m]for i in range(9)]
    result={}
    for k in s[0][0]:
        A=np.array([[x[k] for x in z]for z in s])
        d={}
        for z,order in [('base',list(range(9))),('switch',[0,2,1,3,4,5,6,7,8])]:
            a=A[np.arange(9),order]
            d[z]=dict(per_line=a.tolist(),fit=a[train].sum(),held=a[test].sum(),total=a.sum())
        for name,ids in [('all',list(range(9))),('train',train),('test',test)]:
            # Expected score when the labels within this subset are interchangeable.
            B=A[np.ix_(ids,ids)]
            Q=perms[len(ids)]
            w=B[np.arange(len(ids)),Q].sum(axis=1)
            d[name]=dict(n=len(w),max=w.max(),mean=w.mean(),at_least_base=(w>=B.trace()).sum())
        result[k]=d
    return result
def orientation(t,m):
    # local orientation could differ between sides. Score all transforms on training labels.
    d=[]
    for a,b in [(0,4),(4,7),(7,9)]:
        def score(z):
            cells=[[orient(c,z) for c in m[j]]for j in range(a,b)]
            return [overlap(t[j][:4],cells[j-a])for j in range(a,b)]
        scores=[score(z) for z in range(8)]
        data=[[sum(v[j-a]for j in range(a,b) if j in ids)for ids in [train,test]] for v in scores]
        d.append(data)
    return d
def count_shapes(v,n=25):
    # hypergeometric probability of a subset of n occurrences using <=7 outlines,
    # regardless of which seven. Exact calculation without replacement.
    cnt=Counter(map(shape,v));table=Counter({(0,0):1})
    for c in cnt.values():
        u=Counter()
        for (used,k),value in table.items():
            for j in range(min(c,n-k)+1):u[used+int(j>0),k+j]+=value*comb(c,j)
        table=u
    N=comb(len(v),n);assert sum(z for (s,k),z in table.items() if k==n)==N
    p=sum(z for (s,k),z in table.items() if k==n and s<=7)
    return dict(p=p/N,expected=sum(z*s for (s,k),z in table.items() if k==n)/N)
def dot_exact(t):
    # Keep every position's shape fixed. Shuffle dot counts within row x shape.
    # Track distribution both when holding rows fixed and when pooling rows.
    def calc(groups):
        hist=Counter({0:Fraction(1)})
        for v in groups:
            c=len(v);d=sum(f for g,f in v);a=sum(g for g,f in v)
            u=Counter()
            for j in range(max(0,a+d-c),min(d,a)+1):
                q=Fraction(comb(d,j)*comb(c-d,a-j),comb(c,a))
                for k,r in hist.items():u[k+j]+=q*r
            hist=u
        assert sum(hist.values())==1
        val=sum(g*f for v in groups for g,f in v)
        return dict(value=val,expected=float(sum(i*p for i,p in hist.items())),tail=float(sum(p for i,p in hist.items()if i>=val)))
    return {cond:calc([[(int(j<4),int(dot(x)==2)) for i,r in enumerate(t)for j,x in enumerate(r) if fn(i,x)==group]
            for group in sorted(set(fn(i,x)for i,r in enumerate(t) for x in r))])
            for cond,fn in [('row',lambda i,x:i),('shape',lambda i,x:shape(x)),('both',lambda i,x:(i,shape(x)))]}
def effect(t,m):
    # fixed three subsets. No fitting of letters or of counts on the two challenge rows.
    q=sorted(set(map(shape,flat(m))))
    def counts(a):
        u=flat(a)
        return dict(n=len(u),two=sum(dot(x)==2 for x in u),margin_outline=sum(shape(x) in q for x in u),
                    margin_token=sum(x in flat(m) for x in u))
    return dict(support=[G[i] for i in q],margin=counts(m),first4=counts([r[:4]for r in t]),rest=counts([r[4:]for r in t]),
                initial=counts([r[:1]for r in t]))
if __name__=='__main__':
    perms={k:np.array(list(permutations(range(k))),dtype=np.int16) for k in (2,7,9)}
    assert all(len(set(orient(s,x) for s in flat(P)))==35 for x in range(8))
    result=dict(orders=scores(P,M),alternative=scores(W,F),orient=orientation(P,M),coverage=effect(P,M),
        dot_exact=dot_exact(P),sampling={k:count_shapes(v)for k,v in [('all',flat(P)),('first4',flat([r[:4]for r in P])),('rest',flat([r[4:]for r in P]))]})
    result['variants']={name:dict(effects=effect(t,m),dots=dot_exact(t)) for name,t,m in variants()}
    dump('margins.json',result)
    for k,v in result['orders'].items():print(k,v['base'],v['switch']['total'],v['all'])
    print(result['orient'],result['coverage'],result['dot_exact'],result['sampling'])
