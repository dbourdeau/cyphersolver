import sys,collections,subprocess
sys.path.insert(0,__file__.rsplit('/',1)[0])
from align import *
def table(pairs):
    d=collections.defaultdict(set); dn=collections.defaultdict(set)
    for c,p in pairs:
        B=bigrams(lines(p)); N=nums(digits(c))
        for k,(b,n) in enumerate(zip(B,N)):
            cat=1 if k%2==0 else 2
            if "?" in b: continue
            d[(b,cat)].add(n); dn[(n,cat)].add(b)
    return d,dn
if __name__=='__main__':
    a=sys.argv[1:]; pairs=list(zip(a[0::2],a[1::2]))
    d,dn=table(pairs)
    print('bigram conflicts:',[(k,v) for k,v in d.items() if len(v)>1])
    print('number conflicts:',[(k,v) for k,v in dn.items() if len(v)>1])
    print('entries',len(d))
