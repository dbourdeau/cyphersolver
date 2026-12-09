"""Hard-EM monotone alignment: each group emits a span of 0..3 words (0 = null / word-part continuation).
A codebook M maps repeated groups to one phrase; DP rewards agreement. Compare with shuffled controls."""
import re,random,sys,json
from collections import Counter,defaultdict
rows=[l.rstrip('\n').split('\t') for l in open(__import__('pathlib').Path(__file__).resolve().parent.parent/'transcription.tsv',encoding='utf-8') if not l.startswith('#')]
W=[];G=[];GLINE=[]
for n,p,g in rows:
    n=int(n); ws=[w.lower() for w in re.findall(r"[A-Za-z']+|&",p)]
    if n in(8,32,44,20): ws=ws[1:]
    gs=g.split()
    if n in(8,32,44): gs=gs[1:]
    W+=ws;G+=gs;GLINE+=[n]*len(gs)
SPAN_PEN={0:-1.2,1:0.0,2:-0.9,3:-1.8}
def align_once(G,W,M,band):
    nG,nW=len(G),len(W); NEG=-1e18
    D=[dict() for _ in range(nG+1)]; D[0][0]=(0.0,None)
    for i in range(1,nG+1):
        c=i*nW/nG; g=G[i-1]
        for j in range(max(0,int(c-band)),min(nW,int(c+band))+1):
            best=(NEG,None)
            for s,pen in SPAN_PEN.items():
                pj=j-s
                if pj<0 or pj not in D[i-1]: continue
                v=D[i-1][pj][0]+pen
                if g in M and s>0:
                    v+= 4.0 if M[g]==tuple(W[pj:j]) else -1.5
                if v>best[0]: best=(v,s)
            if best[1] is not None: D[i][j]=best
    # words left over at the end are allowed only via spans, so end at nW (or nearest)
    j=nW if nW in D[nG] else max(D[nG],key=lambda k:D[nG][k][0])
    spans=[None]*nG
    for i in range(nG,0,-1):
        s=D[i][j][1]; spans[i-1]=(j-s,j); j-=s
    return spans
def run(G,W,iters=10,band=45,seed=0):
    rnd=random.Random(seed); cnt=Counter(G); nG,nW=len(G),len(W)
    spans=[(round(i*nW/nG),round(i*nW/nG)+1) for i in range(nG)]
    M={}
    for it in range(iters):
        votes=defaultdict(Counter)
        for i,(a,b) in enumerate(spans):
            if b>a and cnt[G[i]]>1: votes[G[i]][tuple(W[a:b])]+=1
        M={g:c.most_common(1)[0][0] for g,c in votes.items() if c.most_common(1)[0][1]>=2}
        spans=align_once(G,W,M,band)
    votes=defaultdict(Counter)
    for i,(a,b) in enumerate(spans):
        if b>a and cnt[G[i]]>1: votes[G[i]][tuple(W[a:b])]+=1
    cons=sum(c.most_common(1)[0][1] for c in votes.values() if c.most_common(1)[0][1]>1)
    content=sum(c.most_common(1)[0][1] for c in votes.values() if c.most_common(1)[0][1]>1 and any(len(w)>3 for w in c.most_common(1)[0][0]))
    return cons,content,spans,votes
if __name__=='__main__':
    cons,content,spans,votes=run(G,W)
    print('REAL consistent',cons,'content-word consistent',content)
    json.dump({'G':G,'W':W,'spans':spans,'GLINE':GLINE},open(__import__('pathlib').Path(__file__).resolve().parent/'span_align.json','w'))
    N=int(sys.argv[1]) if len(sys.argv)>1 else 0
    res=[]
    for k in range(N):
        g=G[:]; random.Random(k).shuffle(g); r=run(g,W); res.append((r[0],r[1]))
    if N: print('NULL consistent',sorted(x for x,_ in res)); print('NULL content',sorted(y for _,y in res))
