import sys,random
sys.argv=['x','segments2.tsv','x']; sys.path.insert(0,'../scripts')
import rebuild as R
from collections import Counter,defaultdict
key={}
for l in open('key_9307f2ae.tsv',encoding='utf8').read().splitlines()[1:]:
    c,kd,v=l.split('\t')[:3]
    if c.isdigit(): key[c]=v
def rep(name,seg,k):
    h,n=R.score(k,seg); rng=random.Random(1801); ls=sorted((x for x in k if k[x]),key=int); c=[]
    for _ in range(1000):
        v=[k[x] for x in ls]; rng.shuffle(v); q=dict(k); q.update(zip(ls,v)); a,b=R.score(q,seg); c.append(a/b)
    tot=sum(len(s[2]) for s in seg); L=sum(len(s[3]) for s in seg)
    print(f"{name}: numbers {tot}, in key {sum(x in k for s in seg for x in s[2])}; {h}/{n} = {h/n:.3f}; best control {max(c):.3f}, mean {sum(c)/1000:.3f}; letters of the clear covered {h}/{L} = {h/L:.3f}; {'PASS' if h/n>=.85 and h/n>=max(c)+.3 else 'FAIL'}")
print('A. key of No 1 unchanged')
for d in ('4.','5.','11.',''): rep('Nr '+(d[:-1] or '4+5+11'),[s for s in R.S if s[0].startswith(d)],key)
# B: values not in key learned on first halves
def learn(seg,key,it=20):
    N=defaultdict(Counter)
    for _ in range(it):
        def P(x,l):
            if x in key: return .97 if key[x]==l else .03/26
            n=N[x];T=sum(n.values()); return (n[l]+(.15 if l=='' else .85/26))/(T+1)
        M=defaultdict(Counter)
        for s in seg:
            for x,l,_ in R.align(s[2],s[3],P):
                if x not in key: M[x][l]+=1
        if M==N: break
        N=M
    return N
if __name__=='__main__':
    T=[s for s in R.S if s[1]=='T'];H=[s for s in R.S if s[1]=='H']
    N=learn(T,key); new={x:n.most_common(1)[0][0] for x,n in N.items()}
    hx=[s for s in H if any(x in new for x in s[2])]
    print('B. new values from first halves:',len(new),new)
    rep('second halves, key of No 1',H,key); q=dict(key);q.update(new); rep('second halves, key + new values',H,q)
    # only the new values: agreement of each occurrence in the held-out alignment made with the old key
    def P(x,l):
        if x in key: return .97 if key[x]==l else .03/26
        return .15 if l=='' else .85/26
    g=b=0;bad=[]
    for s in H:
        for x,l,_ in R.align(s[2],s[3],P):
            if x in new:
                if new[x]==l: g+=1
                else: b+=1; bad.append((s[0],x,new[x],l))
    print(f'occurrences of new values in second halves: {g} agree of {g+b}; disagreements (segment, number, learned, seen): {bad}')
