import random
from decode import key
from settle import toks
T=[t for t in toks('v24') if t[1]]; idx={(a,b):i for i,(a,b,c) in enumerate(T)}
ref=[l.split('\t') for l in open('ref_v24.tsv').read().split('\n') if l]
n=lambda s:s.replace('j','i').replace('v','u')
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def run(k,detail=False):
    L=[k.get(c,'?') for _,_,c in T]; L=[('#' if len(x)>1 else n(x)) for x in L]
    tot=ok=0;bad=[]
    for lab,a,b,w in ref:
        w=n(w);w0=max(0,idx[lab,int(a)]-3);w1=min(len(L),idx.get((lab,int(b)),idx[lab,int(a)])+4)
        best=len(w);bs=''
        for i in range(w0,w1):
            for j in range(i+1,min(len(L),i+len(w)+6)+1):
                if j>w1+2: break
                s=''.join(L[i:j]);e=ed(s,w)
                if e<best: best,bs=e,s
        tot+=len(w);ok+=len(w)-best
        if best: bad.append((lab,w,bs,best))
    return (ok/tot,tot,bad) if detail else ok/tot
if __name__=='__main__':
    random.seed(24368)
    for f in ('key_K1.tsv','key_K2.tsv'):
        k=key(f);s,t,b=run(k,True);one=[c for c in k if len(k[c])==1];c=[]
        for _ in range(200):
            v=[k[x] for x in one];random.shuffle(v);q=dict(k);q.update(zip(one,v));c.append(run(q))
        print(f,'score %.3f on %d letters, %d words'%(s,t,len(ref)),'controls mean %.3f best %.3f'%(sum(c)/200,max(c)));print('  misses',b)
