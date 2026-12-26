"""Next-letter rule seen from the twin, without using it: the two dispatches are aligned under the PUBLISHED key K0 only (letters have no value there).
Listed: every place where a sign stands alone between two matching neighbours, faces one sign of the other dispatch, and exactly one of the two has a K0 value."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from collate import *
def k0(x): return [(p,t,dec(t,K0) or '['+t+']') for p,t,_ in x]
a,b=k0(fl(A)),k0(fl(B)); c=Counter(); o=[]
for op,i,j,k,l in difflib.SequenceMatcher(None,[t[2] for t in a],[t[2] for t in b],False).get_opcodes():
    if op!='replace' or j-i!=1 or l-k!=1: continue
    x,y=a[i],b[k]
    if x[2].startswith('[')==y[2].startswith('['): continue
    u,v=(x,y) if x[2].startswith('[') else (y,x)
    r=dec(u[1],K1); c[(u[1],v[1],v[2],r,'agrees' if r==v[2] else 'code word or other' if r is None else 'DIFFERS')]+=1
o=[f'{n} x {u} faces {v} = {w}; rule gives {r}: {s}' for (u,v,w,r,s),n in c.most_common()]
g=Counter(); 
for (u,v,w,r,s),n in c.items(): g[s]+=n
o.append('total: '+', '.join(f'{k} {v}' for k,v in g.items()))
p=H/'LETTERS-TWIN.txt'; assert not p.exists(); p.write_text('\n'.join(o)+'\n',encoding='utf-8'); print('\n'.join(o))
