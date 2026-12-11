# Viterbi d'alignement sous clé partielle (portion de construction seulement)
import sys,math,json,re
sys.path.insert(0,'/private/tmp/claude-502/-Users-bdudout-Documents-CyberRisk-CyberRisk/48b5b555-43ba-4dab-b206-39e14df98bcc/scratchpad/carp/tools')
from segs import segments
SEG=segments()
K=json.load(open(sys.argv[1]))   # tok -> [values]
BAND=70
def lp(tok,ch):
    if tok in K:
        return 0.0 if ch in K[tok] else -9.0
    return {0:-3.5,1:-2.5,2:-4.0,3:-6.0}[len(ch)]
res=[]
for C,P in SEG:
    C=re.sub('1605|1600|1631|1611','',C) if False else C
    n,m=len(C),len(P); NEG=-1e18
    best=[dict() for _ in range(n+1)]; bp=[dict() for _ in range(n+1)]; best[0][0]=0
    for i in range(n):
        for j,v in best[i].items():
            c=[(1,0,-7.0,None)]+[(2,k,None,P[j:j+k]) for k in range(4) if j+k<=m and i+2<=n]
            for di,dj,l,ch in c:
                ni,nj=i+di,j+dj
                if abs(nj-int(ni*m/n))>BAND: continue
                if l is None: l=lp(C[i:i+2],ch)
                w=v+l
                if w>best[ni].get(nj,NEG): best[ni][nj]=w; bp[ni][nj]=(i,j,ch)
    i,j=n,m; al=[]
    while (i,j)!=(0,0):
        pi,pj,ch=bp[i][j]; al.append((C[pi:i],'#' if ch is None else (ch or '∅'))); i,j=pi,pj
    al.reverse(); res.append(al)
from collections import defaultdict
st=defaultdict(lambda: defaultdict(int))
for al in res:
    for t,c in al:
        if len(t)==2: st[t][c]+=1
json.dump(res,open(sys.argv[2],'w'))
for al in res:
    print(' '.join((f'{t}={c}' if t in K else f'[{t}={c}]') for t,c in al)); print()
print('--- tokens non clés')
for t in sorted(st):
    if t not in K: print(t,sorted(st[t].items(),key=lambda x:-x[1])[:6])
