"""Two independent copies of one cipher, group by group.
usage: python3 compare_copies.py first.txt second.txt [differences.tsv]"""
import sys,difflib
from groups import groups
a=[g for g in groups(sys.argv[1]) if g[2]=='g'];b=[g for g in groups(sys.argv[2]) if g[2]=='g']
def cost(x,y): return 0 if x==y else 1-.5*difflib.SequenceMatcher(None,x,y).ratio()
N,M=len(a),len(b);H=[[0]*(M+1) for _ in range(N+1)]
for i in range(N+1):
    for j in range(M+1):
        if not i or not j: H[i][j]=.8*(i+j);continue
        H[i][j]=min(H[i-1][j-1]+cost(a[i-1][1],b[j-1][1]),H[i-1][j]+.8,H[i][j-1]+.8)
i,j=N,M;P=[]
while i or j:
    if i and j and abs(H[i][j]-H[i-1][j-1]-cost(a[i-1][1],b[j-1][1]))<1e-9: i-=1;j-=1;P.append((i,j))
    elif i and abs(H[i][j]-H[i-1][j]-.8)<1e-9: i-=1;P.append((i,None))
    else: j-=1;P.append((None,j))
P=P[::-1];same=sum(i is not None and j is not None and a[i][1]==b[j][1] for i,j in P)
print(f'groups: {N} and {M}; same at the same place: {same} ({same/max(N,M):.1%} of the longer copy)')
if len(sys.argv)>3:
    with open(sys.argv[3],'w',encoding='utf8') as f:
        f.write('place\tfirst\tsecond\tcontext_in_second\n')
        for i,j in P:
            x=a[i][1] if i is not None else '-';y=b[j][1] if j is not None else '-'
            if x!=y or j is not None and b[j][3]:
                q=j if j is not None else last
                f.write(f"{b[q][0]}\t{x}\t{y}{'?' if j is not None and b[j][3] else ''}\t{' '.join(g[1] for g in b[max(0,q-3):q+4])}\n")
            if j is not None: last=j
