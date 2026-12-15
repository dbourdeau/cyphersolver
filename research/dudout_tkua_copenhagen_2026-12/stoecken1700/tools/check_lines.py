import sys; sys.path.insert(0,sys.argv[1])
from common import *
for a,b in [('tD','gD')]:
    N=read_numbers(a); G=read_gloss(b)
    for lid in sorted(set(N)|set(G)):
        n=[x for x in N.get(lid,[]) if x!='#']; g=[c for s in G.get(lid,[]) if s[0]!='CLEAR' for c in s[0]]
        if n!=g: print(lid,'\n  N',' '.join(n),'\n  G',' '.join(g))
