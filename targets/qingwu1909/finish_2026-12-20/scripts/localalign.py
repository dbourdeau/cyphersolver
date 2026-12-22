"""Local (Smith-Waterman) alignment of a Wu telegram body with a clear text, seeded by a key layer.
usage: localalign.py <cat> <clear_norm.txt> <layers: K1|K1K3|K1K3K2> [min_score]
Scores: +4 group decodes to the clear char (variants 烟/煙 于/於 equal); -3 decodes to a different char; -1 undecoded; gap -2.
Prints all non-overlapping local segments with score >= min_score (default 12)."""
import sys, os, csv
sys.path.insert(0, os.path.dirname(__file__))
from common import T, k1_frozen, key_main
VAR={'烟':'煙','于':'於','減':'減','减':'減'}
nv=lambda c: VAR.get(c,c)
cat, clearf, layers = sys.argv[1], sys.argv[2], sys.argv[3]
mins = int(sys.argv[4]) if len(sys.argv)>4 else 12
K={}
for c,(ch,g) in k1_frozen().items():
    if g in 'AB' and c!='1735': K[c]=ch
if 'K3' in layers or 'K2' in layers:
    for c,(ch,ly) in key_main().items():
        if ('K3' in layers and ly.startswith('K3')) or ('K2' in layers and ly.startswith('K2')): K.setdefault(c,ch)
if 'K4' in layers:
    sys.path.insert(0,'.'); from common import k4
    for c,ch in k4().items(): K.setdefault(c,ch)
rows=list(csv.DictReader(open(os.path.join(T,'readings',f'T{cat}_reading.tsv'),encoding='utf8'),delimiter='\t'))
body=[r for r in rows if r['layer']!='address']
G=[r['group_used'] for r in body]
clear=open(clearf,encoding='utf8').read().strip()
n,m=len(clear),len(G)
used_c=[False]*n; used_g=[False]*m
segs=[]
for rep in range(12):
    S=[[0]*(m+1) for _ in range(n+1)]; best=(0,0,0)
    for i in range(1,n+1):
        for j in range(1,m+1):
            if used_c[i-1] or used_g[j-1]: S[i][j]=0; continue
            g=G[j-1]; d=K.get(g)
            s=4 if d and nv(d)==nv(clear[i-1]) else (-3 if d else -1)
            v=max(0,S[i-1][j-1]+s,S[i-1][j]-2,S[i][j-1]-2); S[i][j]=v
            if v>best[0]: best=(v,i,j)
    if best[0]<mins: break
    v,i,j=best; path=[]
    while i>0 and j>0 and S[i][j]>0:
        g=G[j-1]; d=K.get(g); s=4 if d and nv(d)==nv(clear[i-1]) else (-3 if d else -1)
        if S[i][j]==S[i-1][j-1]+s: path.append((i-1,j-1)); i-=1; j-=1
        elif S[i][j]==S[i-1][j]-2: path.append((i-1,None)); i-=1
        else: path.append((None,j-1)); j-=1
    path.reverse()
    for a,b in path:
        if a is not None: used_c[a]=True
        if b is not None: used_g[b]=True
    segs.append((v,path))
for v,path in segs:
    print(f'== segment score {v}')
    for a,b in path:
        ch=clear[a] if a is not None else '-'
        g=G[b] if b is not None else '----'; d=K.get(g,'') if b is not None else ''
        tag='=' if d and nv(d)==nv(ch) else ('X' if d else ('?' if a is not None and b is not None else ''))
        print(f"  {'' if a is None else a}\t{ch}\t{'' if b is None else b+1}\t{g}\t{d}\t{tag}")
