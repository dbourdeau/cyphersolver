import sys,difflib
sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import *
D=sys.argv[1]
A={**load(D+'/A1.txt'),**load(D+'/A2.txt')};B={**load(D+'/B1.txt'),**load(D+'/B2.txt')}
n=0
for c in A:
    a,b=groups(A[c]),groups(B[c]); a0=[x[:2] for x in a]; b0=[x[:2] for x in b]
    sp=[]
    for op,i,j,k,l in difflib.SequenceMatcher(None,a0,b0,autojunk=False).get_opcodes():
        if op=='equal':
            for x in range(j-i):
                if a[i+x].endswith('?') or b[k+x].endswith('?'): sp.append((i+x,i+x+1,[a0[i+x]]))
        else: sp.append((i,j,sorted({' '.join(a0[i:j]),' '.join(b0[k:l])})))
    m=[]
    for i,j,v in sp:
        if m and i-m[-1][1]<=0: m[-1][1]=j; m[-1][2].append(v)
        else: m.append([i,j,[v]])
    for i,j,v in m:
        n+=1; print(f"{n}\t{c}\t{i}\t{j}\tavant: {' '.join(a0[max(0,i-5):i]) or '(debut)'}\tapres: {' '.join(a0[j:j+5]) or '(fin)'}\t{j-i} groupe(s) selon une copie")
