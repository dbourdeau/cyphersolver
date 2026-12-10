"""Iterative alignment of a clear text with a code-group transcription (monoalphabetic code book assumption).
usage: python3 nwalign.py <clear.txt> <groups.tsv> <skip_index_list> <out.tsv>
Groups TSV: helper format (reading, alt). Score: +3 if a group reading/alt equals the char's current majority code,
-1 mismatch, gap -2. Mapping re-estimated from aligned pairs each round."""
import sys, collections
clear=''.join(l.strip() for l in open(sys.argv[1],encoding='utf8') if not l.startswith('#'))
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[2],encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
skip=set(int(x) for x in sys.argv[3].split(',') if x)
G=[]
for k,r in enumerate(rows):
    if k in skip: continue
    alts=[r[4]]+[a for a in (r[5].split('/') if len(r)>5 else []) if a]
    G.append((k,r,alts))
def match(a,b):
    if '?' not in a: return a==b
    return len(a)==len(b) and all(x=='?' or x==y for x,y in zip(a,b))
def estimate(pairs):
    votes=collections.defaultdict(collections.Counter)
    for ch,alts in pairs:
        for j,a in enumerate(alts):
            if '?' in a: continue
            votes[ch][a]+= 2 if j==0 else 1
    return {ch:c.most_common(1)[0][0] for ch,c in votes.items()}
# init: diagonal pairing
mp=estimate([(clear[i],G[i][2]) for i in range(min(len(clear),len(G)))])
for it in range(6):
    n,m=len(clear),len(G)
    cnt=collections.Counter(clear)
    inv={v:k for k,v in mp.items() if cnt[k]>=2}
    S=[[0]*(m+1) for _ in range(n+1)]; B=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1): S[i][0]=-2*i; B[i][0]=1
    for j in range(1,m+1): S[0][j]=-2*j; B[0][j]=2
    for i in range(1,n+1):
        ch=clear[i-1]; code=mp.get(ch)
        for j in range(1,m+1):
            alts=G[j-1][2]
            if code and any(match(a,code) for a in alts): s=3
            elif alts[0] in inv and inv[alts[0]]!=ch: s=-3
            else: s=-1
            best=S[i-1][j-1]+s; b=0
            if S[i-1][j]-2>best: best=S[i-1][j]-2; b=1
            if S[i][j-1]-2>best: best=S[i][j-1]-2; b=2
            S[i][j]=best; B[i][j]=b
    i,j=n,m; al=[]
    while i>0 or j>0:
        b=B[i][j]
        if i>0 and j>0 and b==0: al.append((i-1,j-1)); i-=1; j-=1
        elif i>0 and (j==0 or b==1): al.append((i-1,None)); i-=1
        else: al.append((None,j-1)); j-=1
    al.reverse()
    mp=estimate([(clear[a],G[b][2]) for a,b in al if a is not None and b is not None])
    good=sum(1 for a,b in al if a is not None and b is not None and any(match(x,mp.get(clear[a],'####')) for x in G[b][2]))
    print('iter',it,'score',S[n][m],'consistent',good,'gaps',sum(1 for a,b in al if a is None or b is None),file=sys.stderr)
with open(sys.argv[4],'w',encoding='utf8') as f:
    f.write('ci\tchar\tgi\tpart\tpage\trow\tcol\treading\talt\tnote\tmajority\tok\n')
    for a,b in al:
        ch=clear[a] if a is not None else '-'
        if b is not None:
            k,r,alts=G[b]
            code=mp.get(ch,'')
            ok='Y' if any(match(x,code) for x in alts) else 'N'
            f.write(f"{a if a is not None else ''}\t{ch}\t{k}\t"+'\t'.join(r[:6]+[r[6] if len(r)>6 else ''])+f"\t{code}\t{ok}\n")
        else:
            f.write(f"{a}\t{ch}\t\t\t\t\t\t\t\t\t{mp.get(ch,'')}\tGAP\n")
