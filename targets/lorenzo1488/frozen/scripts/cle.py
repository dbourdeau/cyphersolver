import sys,collections,json
def load(fn,lines=None):
    P=[]
    for r in open(fn,encoding='utf-8'):
        if r.startswith('#') or not r.strip(): continue
        l,s,v,w=r.rstrip('\n').split('\t'); s=s.split(); v=v.split(); assert len(s)==len(v),r
        if lines is None or l in lines: P.append((s,v))
    return P
def key(P):
    c=collections.defaultdict(collections.Counter)
    for s,v in P:
        for a,b in zip(s,v): c[a][b]+=1
    return {a:x.most_common(1)[0][0] for a,x in c.items()},c
if __name__=='__main__':
    k,c=key(load(sys.argv[1])); 
    for a in sorted(k): print(a,k[a],dict(c[a]),sep='\t')
