import sys,difflib; sys.path.insert(0,'.')
from parse import toks
for f in sys.argv[1:]:
    a,b=toks(f'copies/{f}_A.txt'),toks(f'copies/{f}_B.txt')
    A=[x for x,_ in a];B=[x for x,_ in b]
    print(f,sum(x.isdigit() for x in A),sum(x.isdigit() for x in B))
    for o,i,j,k,l in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if o!='equal': print('  ',a[min(i,len(a)-1)][1],A[max(0,i-3):i],A[i:j],'|',B[k:l],A[j:j+3])
