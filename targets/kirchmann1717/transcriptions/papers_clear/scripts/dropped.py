"""dropped.py RUNS DIR: decoded letters or names that no word of the reading takes up (two or more in a row, or a name): a check for silently dropped groups"""
import re,sys
from pathlib import Path
H=Path(__file__).resolve().parent.parent; K=H.parent/'flemming_kirchmann_finish2_2026-12-20/wtk/targets/kirchmann1717'
sys.path.insert(0,str(K/'scripts')); a=sys.argv; sys.argv=[a[0],'--no-doubt-rule']
import count_reading as C
pl,st=C.load_key(K/'keys/R5075_key.tsv'); T={}
def trans(p):
    if p not in T: T[p]={x['run_no']:x['numbers'].split() for x in C.rows(H/a[2]/f'{p}_settled.tsv')}
    return T[p]
for r in C.rows(a[1]):
    t=trans(r['page'])[r['run']]; ds=[];sg=[]
    for v,i,vals in C.decode(t,pl,st):
        for s in C.syms(v): ds.append(s);sg.append(i)
    rs=[s for k,ss,raw in C.parse_reading(r['reading']) for s in ss]; miss=[]; cur=[]
    for i,j in C.align(ds,rs):
        bad=i is not None and (j is None)
        if bad: cur.append(i)
        else:
            if cur: miss.append(cur); cur=[]
    if cur: miss.append(cur)
    for m in miss:
        if len(m)>1 or not isinstance(ds[m[0]],str): print(r['page'],r['run'],'groups',sg[m[0]],'-',sg[m[-1]],[ds[x] for x in m],'|',' '.join(t[max(0,sg[m[0]]-2):sg[m[-1]]+3]),'|',r['reading'][:60])
