"""Decode keytest/LINES.tsv with the key as filed; 200-225 read as struck (the office's long line hides the numbers' own strokes)."""
import sys,csv; sys.argv=['x','--no-doubt-rule']
from pathlib import Path
H=Path(__file__).resolve().parent.parent; K=H.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717'; sys.path.insert(0,str(K/'scripts'))
import count_reading as C, random
pl,st=C.load_key(K/'keys/R5075_key.tsv')
def dec(t,pl=pl,st=st): return ''.join(v if v and v[0]!='[' else f' {v} ' if v else '?' for v,_,_ in C.decode(['x'+g if g.isdigit() and 200<=int(g)<=225 else g for g in t],pl,st))
import difflib
def lcs(a,b):
    D=[0]*(len(b)+1)
    for x in a:
        p=0
        for j,y in enumerate(b,1): q=D[j]; D[j]=p+1 if x==y else max(D[j],D[j-1]); p=q
    return D[-1]
R=list(csv.DictReader(open(H/'keytest/LINES.tsv'),delimiter='\t')); random.seed(1); R.insert(8,dict(zip(R[0],open(H/'keytest/LINE_0073R.tsv').read().rstrip('\n').split('\t'))))
lk=[k for k in pl if len(pl[k])<3]; ls=[k for k in st if len(st[k])<3]
def score(rows,pl,st): 
    a=b=0
    for r in rows: d=C.norm(''.join(x for x in dec(r['numbers'].split(),pl,st) if x!='?')); g=C.norm(r['gloss_of_the_time']); a+=lcs(d,g); b+=len(g)
    return a/b
for r in R: print(r['page'],r['line'],'|',dec(r['numbers'].split()),'|',r['gloss_of_the_time'])
for nm,rows in(('0070R-0077R',[r for r in R if r['page']!='0041L']),('0041L',[r for r in R if r['page']=='0041L'])):
    s=score(rows,pl,st); n=[]
    for _ in range(200):
        a=[pl[k] for k in lk]; random.shuffle(a); p={**pl,**dict(zip(lk,a))}; b=[st[k] for k in ls]; random.shuffle(b); n.append(score(rows,p,{**st,**dict(zip(ls,b))}))
    print(nm,'share of the gloss letters found in order',round(s,3),'; 200 shuffled keys: best',round(max(n),3),'mean',round(sum(n)/200,3))
