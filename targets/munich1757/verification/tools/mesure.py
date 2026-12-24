"""Held-out test. For each run of groups the known groups' values must be found, in order, in the period gloss of that run."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from runs import runs
def key(p,grades):
    k={}
    for l in open(p,encoding='utf-8').read().splitlines()[1:]:
        g,v,gr,m,w=l.split('\t')
        if gr in grades and m!='-': k[g]=tuple(x.replace(' ','') for x in m.split(','))
    return k
def best(vals,t):
    """max number of values matched as disjoint substrings in order"""
    L=len(t); cur=[0]*(L+1)
    for alts in vals:
        new=cur[:]
        for a in alts:
            i=t.find(a)
            while i>=0:
                e=i+len(a); new[e]=max(new[e],cur[i]+1); i=t.find(a,i+1)
        for i in range(1,L+1): new[i]=max(new[i],new[i-1])
        cur=new
    return cur[L]
def score(R,k):
    m=n=0
    for ns,t in R:
        v=[k[x] for x in ns if x in k]; n+=len(v); m+=best(v,t)
    return m,n
def main(keyf,files,grades):
    k=key(keyf,grades)
    for f in files:
        R=[([x.rstrip('~') for x in r['n']],r['g'].replace(' ','').replace('|','')) for r in runs(f)]
        tot=sum(len(a) for a,_ in R); m,n=score(R,k)
        print(f,'grades',grades,'groups',tot,'with value',n,'found in gloss',m,'rate',round(m/max(n,1),3))
        for seed in(1757,16,2412):
            rnd=random.Random(seed); g=sorted(k); W=[]
            for _ in range(200):
                v=[k[x] for x in g]; rnd.shuffle(v); a,b=score(R,dict(zip(g,v))); W.append(a/max(b,1))
            print('  seed',seed,'shuffled keys: mean',round(sum(W)/200,3),'max',round(max(W),3),'>= real:',sum(w>=m/max(n,1) for w in W))
if __name__=='__main__': main(sys.argv[1],sys.argv[3:],sys.argv[2])
