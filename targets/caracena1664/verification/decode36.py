import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from common import *
K={}
for l in open(W+'key.tsv').read().splitlines()[1:]:
    s,v=l.split('\t')[:2]; K[s]='' if v=='(null)' else v
T=toks('readerB.txt','s36')
print(' '.join(f'{t}={K.get(t,"?")}' for t in T))
print(''.join(K.get(t,'?') for t in T))
