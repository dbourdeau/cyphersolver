import re,random,sys
from collections import Counter,defaultdict
rows=[l.rstrip('\n').split('\t') for l in open(__import__('pathlib').Path(__file__).resolve().parent.parent/'transcription.tsv',encoding='utf-8') if not l.startswith('#')]
W=[];G=[]
for n,p,g in rows:
    n=int(n); ws=[w.lower() for w in re.findall(r"[A-Za-z']+|&",p)]
    if n in(8,32,44,20): ws=ws[1:]
    gs=g.split()
    if n in(8,32,44): gs=gs[1:]
    W+=ws;G+=gs
def run(G,W,iters=8,band=40,verbose=False):
    nG,nW=len(G),len(W); cnt=Counter(G)
    M={}
    align=[round(i*nW/nG) for i in range(nG)]
    for it in range(iters):
        votes=defaultdict(Counter)
        for i,j in enumerate(align):
            if j is not None and cnt[G[i]]>1: votes[G[i]][W[j]]+=1
        M={g:c.most_common(1)[0][0] for g,c in votes.items() if c.most_common(1)[0][1]>=2}
        # DP: moves diag(1g->1w), gskip (group->no word), wskip(word->no group)
        NEG=-1e9; INF=NEG
        D={(0,0):(0.0,None)}
        for i in range(nG+1):
            c=i*nW/nG
            for j in range(max(0,int(c-band)),min(nW,int(c+band))+1):
                if (i,j)==(0,0): continue
                best=(NEG,None)
                if i>0 and j>0 and (i-1,j-1) in D:
                    g=G[i-1]; s=0.0
                    if g in M: s= 3.0 if M[g]==W[j-1] else -1.0
                    v=D[(i-1,j-1)][0]+s
                    if v>best[0]: best=(v,'d')
                if i>0 and (i-1,j) in D:
                    v=D[(i-1,j)][0]-0.8
                    if v>best[0]: best=(v,'g')
                if j>0 and (i,j-1) in D:
                    v=D[(i,j-1)][0]-0.8
                    if v>best[0]: best=(v,'w')
                if best[1]: D[(i,j)]=best
        i,j=nG,nW; al=[None]*nG
        while (i,j)!=(0,0):
            m=D[(i,j)][1]
            if m=='d': al[i-1]=j-1; i-=1;j-=1
            elif m=='g': i-=1
            else: j-=1
        align=al
    cons=0;tot=0
    votes=defaultdict(Counter)
    for i,j in enumerate(align):
        if j is not None and cnt[G[i]]>1: votes[G[i]][W[j]]+=1
    for g,c in votes.items():
        tot+=sum(c.values()); cons+=c.most_common(1)[0][1] if c.most_common(1)[0][1]>1 else 0
    return cons,tot,align,votes
cons,tot,al,votes=run(G,W)
print('real consistent',cons,'of',tot)
if len(sys.argv)>1:
    null=[]
    for k in range(int(sys.argv[1])):
        g=G[:]; random.shuffle(g); null.append(run(g,W)[0])
    print('null',sorted(null))
import json
json.dump({'G':G,'W':W,'align':al},open(__import__('pathlib').Path(__file__).resolve().parent/'align.json','w'))
for g,c in sorted(votes.items(),key=lambda x:-sum(x[1].values())): print(g,dict(c))
