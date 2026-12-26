"""dec.py FILE [FILE...]: decode transcriptions with the rule in rule.py.
Transcription format: lines starting with # are notes. Words separated by spaces. A section starts with its indicator written *Word
(or *Word=N to force N lines). Words in {braces} are left out (operator's notes). 'x(11)' style digits stay with their word.
*Word=N/r: route r from rule.ROUTES_OTHER. *Word@s: the clear text starts at cell s+1 of the grid and wraps round (seen once, 011-0231).
Columns k = (words+1)/(n+1) (blind after every column but the last); if that is not whole, k = words/(n+1) (blind after every column)."""
import sys,re
from rule import ROUTES,decode,TABLE,ROUTES_OTHER
from table2 import TABLE2
TABLE={**TABLE,**TABLE2}
def sections(t):
    toks=[w for w in t.split() if not (w.startswith('{') and w.endswith('}'))]
    S=[];cur=None
    for w in toks:
        if w.startswith('*'): cur=[w[1:],[]]; S.append(cur)
        elif cur: cur[1].append(w)
    return S
def run(f,quiet=False):
    t='\n'.join(l for l in open(f).read().splitlines() if not l.startswith('#'))
    out=[]
    for ind,body in sections(t):
        ind,_,rname=ind.partition('/')
        ind,_,rot=ind.partition('@'); rot=int(rot) if rot else 0
        name,_,force=ind.partition('=')
        n=int(force) if force else TABLE.get(name.lower())
        if not n: out.append((name,None,None,'NO LINE NUMBER FOR '+name,body)); continue
        L=len(body)
        if (L+1)%(n+1)==0: k=(L+1)//(n+1); last=False; spare=0
        elif L%(n+1)==0: k=L//(n+1); last=True; spare=0
        else:
            k=(L+1)//(n+1); last=False; spare=L+1-k*(n+1)
        route=ROUTES_OTHER[rname] if rname else ROUTES.get(k)
        if rname and len(route)!=k: out.append((name,n,k,f'ROUTE {rname} HAS {len(route)} COLUMNS, GRID {k}',body)); continue
        if not route: out.append((name,n,k,f'NO ROUTE FOR {k} COLUMNS (spare {spare})',body)); continue
        d=decode(body,n,route,1,last)
        if not d: out.append((name,n,k,'LENGTH',body)); continue
        g,bl,rest=d
        flat=[w for r in g for w in r]; flat=flat[rot:]+flat[:rot]
        out.append((name,n,k,' '.join(flat),{'blinds':[b[0] for b in bl if b],'spare':rest,'rot':rot}))
    if not quiet:
        print('==',f)
        for o in out: print(f'  [{o[0]} n={o[1]} k={o[2]}]',o[3],'\n     ',o[4] if not isinstance(o[4],list) else '')
    return out
if __name__=='__main__':
    for f in sys.argv[1:]: run(f)
