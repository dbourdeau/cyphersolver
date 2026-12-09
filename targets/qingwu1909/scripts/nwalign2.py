"""Alignment of clear text with code groups, with seed key anchors.
Score: +4 if group (or alt) equals a seed code for the char; +2 if equals current learned code (n>=2 support);
-3 if group's code is a seed/learned code of a different char; -1 otherwise; gap -2.
usage: nwalign2.py clear.txt groups.tsv seed.tsv skipidx out.tsv"""
import sys, collections
sys.path.insert(0,'scripts')
from decode import load_key
clear=''.join(l.strip() for l in open(sys.argv[1],encoding='utf8') if not l.startswith('#'))
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[2],encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
seedk=load_key(sys.argv[3]); skip=set(int(x) for x in sys.argv[4].split(',') if x)
seed={}  # char -> set(codes)
for c,chs in seedk.items():
    for ch in chs: seed.setdefault(ch,set()).add(c)
G=[(k,r,[r[4]]+[a for a in r[5].split('/') if a]) for k,r in enumerate(rows) if k not in skip]
learned={}
for it in range(5):
    code2ch={}
    for ch,cs in seed.items():
        for c in cs: code2ch[c]=ch
    for ch,c in learned.items(): code2ch.setdefault(c,ch)
    n,m=len(clear),len(G)
    S=[[0.0]*(m+1) for _ in range(n+1)]; B=[[0]*(m+1) for _ in range(n+1)]
    for i in range(1,n+1): S[i][0]=-2*i; B[i][0]=1
    for j in range(1,m+1): S[0][j]=-2*j; B[0][j]=2
    for i in range(1,n+1):
        ch=clear[i-1]; sc=seed.get(ch,set()); lc=learned.get(ch)
        for j in range(1,m+1):
            alts=G[j-1][2]
            if any(a in sc for a in alts): s=4
            elif lc and any(a==lc for a in alts): s=2
            elif any(a in code2ch and code2ch[a]!=ch for a in alts[:1]): s=-3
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
    votes=collections.defaultdict(collections.Counter)
    for a,b in al:
        if a is None or b is None: continue
        for x,alt in enumerate(G[b][2]):
            if '?' not in alt: votes[clear[a]][alt]+= 2 if x==0 else 1
    learned={}
    for ch,c in votes.items():
        code,v=c.most_common(1)[0]
        if v>=3: learned[ch]=code
    print('iter',it,S[n][m],file=sys.stderr)
with open(sys.argv[5],'w',encoding='utf8') as f:
    f.write('ci\tchar\tgi\tpage\trow\tcol\treading\talt\tseed\tlearned\tstatus\n')
    for a,b in al:
        ch=clear[a] if a is not None else '-'
        sc=','.join(sorted(seed.get(ch,[]))); lc=learned.get(ch,'')
        if b is None:
            f.write(f"{a}\t{ch}\t\t\t\t\t\t\t{sc}\t{lc}\tCLEAR_ONLY\n"); continue
        k,r,alts=G[b]
        st='SEED' if any(x in seed.get(ch,()) for x in alts) else ('LEARN' if lc and lc in alts else ('X' if ch!='-' else 'CIPHER_ONLY'))
        f.write(f"{'' if a is None else a}\t{ch}\t{k}\t{r[1]}\t{r[2]}\t{r[3]}\t{r[4]}\t{r[5]}\t{sc}\t{lc}\t{st}\n")
