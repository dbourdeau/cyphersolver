# Protocol 3, point 2.
import random
from agree3 import load
from decode import key
from measure_v24 import ed,n
FIX={'v16LL2:17':'19','v16LL16:10':'19','v16RL1:13':'19','v16RL3:14':'19'}
S=[(FIX.get(p,c),p) for c,p in load('copies/E_v16.txt')]
ix={p:i for i,(c,p) in enumerate(S)}
ref=[l.split('\t') for l in open('ref_v16.tsv').read().split('\n') if l]
def run(k,detail=False):
    L=[]
    for c,p in S:
        v=k.get(c,'?')
        if v!='': L.append((ix[p],'#' if len(v)>1 else n(v)))
    tot=ok=0;out=[]
    for lab,a,b,w in ref:
        w=n(w);i0=ix[f'{lab}:{a}'];i1=ix[f'{lab}:{b}'];lo=i0-3;hi=max(i1+3,i0+len(w)+4)
        s=[x for i,x in L if lo<=i<=hi];best=len(w);bs=''
        for i in range(len(s)):
            for j in range(i+1,len(s)+1):
                e=ed(''.join(s[i:j]),w)
                if e<best: best,bs=e,''.join(s[i:j])
        tot+=len(w);ok+=len(w)-best;out.append((lab,w,bs,best))
    return (ok/tot,tot,out) if detail else ok/tot
if __name__=='__main__':
    random.seed(16368);k=key('key_K3.tsv');s,t,o=run(k,True);one=[c for c in k if len(k[c])==1];c=[]
    for _ in range(200):
        v=[k[x] for x in one];random.shuffle(v);q=dict(k);q.update(zip(one,v));c.append(run(q))
    print('K3 on scan 16: %.3f, %d letters, %d words; controls mean %.3f best %.3f'%(s,t,len(ref),sum(c)/200,max(c)))
    print('PASS' if s>=.85 and s>=max(c)+.3 else 'FAIL');print([x for x in o if x[3]])
