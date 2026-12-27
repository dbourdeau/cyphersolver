import sys,difflib
sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import *
D=sys.argv[1]
A={**load(D+'/A1.txt'),**load(D+'/A2.txt')};B={**load(D+'/B1.txt'),**load(D+'/B2.txt')}
T=E=0
for c in A:
    a,b=groups(A[c]),groups(B[c]); T+=len(a); df=[]
    a0=[x[:2] for x in a]; b0=[x[:2] for x in b]
    for op,i,j,k,l in difflib.SequenceMatcher(None,a0,b0,autojunk=False).get_opcodes():
        if op!='equal': df.append(f"@{i} {' '.join(a[max(0,i-3):i])} [A:{' '.join(a[i:j])} | B:{' '.join(b[k:l])}] {' '.join(a[j:j+3])}")
    q=sum(x.endswith('?') for x in a); r=sum(x.endswith('?') for x in b)
    E+=len(df); print(c,len(a),len(b),'diff',len(df),'doubt',q,r); [print('   ',x) for x in df]
print(T,E)
