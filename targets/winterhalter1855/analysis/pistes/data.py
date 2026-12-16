"""Shared fixed data. 1-based positions in reports. Freeze L5 & L8 before fitting."""
from pathlib import Path
from collections import Counter
import itertools, json, ast, csv
import numpy as np
here=Path(__file__).resolve().parent
orig=here.parent/'original'
def read(file):
    return [list(map(int,l.split())) for l in (orig/(file+'.txt')).read_text().splitlines() if l.strip()]
P,M,W,F=map(read,['bas-photo','marges-photo','wff','marges'])
codes='1a 1b 1c 1d 2a 2b 2c 3a 3b'.split()
static={s.targets[0].id:ast.literal_eval(s.value) for s in ast.parse((orig/'positions.py').read_text()).body if isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name) and s.targets[0].id in ['X','Y','gname']}
X,Y,G=map(static.get,['X','Y','gname'])
def dot(t):return t//10%3
def shape(t):return t%10-1+9*(t>=30)
def token(s,d):return (s+1 if s<9 else s+22)+d*10
def flat(t):return list(itertools.chain.from_iterable(t))
def fmt(t):return ' '.join(f'{v:02d}' for v in t)
def dump(name,d):
    Path(name).write_text(json.dumps(d,ensure_ascii=False,indent=2,default=lambda v:v.item())+'\n')
def rows(t,idx):return [t[i] for i in idx]
train=[0,1,2,3,5,6,8]
test=[4,7]
def variants():
    for a,b,c,d in itertools.product(range(2),repeat=4):
        t=[r[:] for r in (P,W)[a]]
        if c:t[7][6:8]=[13,3]
        if d:t[7][20]=3
        yield f'{a}{b}{c}{d}',t,(M,F)[b]
def anchors(t):
    return [next((j for j in range(len(r)-1) if r[j:j+2]==[43,34]),None) for r in t]
assert list(map(len,P))==list(map(len,X))==[27,25,31,25,23,31,31,29,35]
assert sum(map(len,P))==257 and sum(map(len,M))==25 and len(set(flat(P+M)))==35
assert all(token(shape(i),dot(i))==i for i in set(flat(P+M)))
assert all(anchors(P)[i] is None for i in test)
if __name__=='__main__':
    print(len(set(flat(rows(P,train)))),len(flat(rows(P,train))), sorted(set(flat(rows(P,test)))-set(flat(rows(P,train)))))
    print('training', [fmt(x)for x in rows(P,train)])
