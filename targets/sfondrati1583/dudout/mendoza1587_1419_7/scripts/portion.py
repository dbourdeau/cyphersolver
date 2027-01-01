"""The portion held out (PROTOCOL.md): lines a01-a15 whole, and a16 up to the end of the text of line b01 of 1419,5."""
from klib import *
def held(R):
    d=dict(R); S=[(f'a{i:02d}',d[f'a{i:02d}']) for i in range(1,16)]; L=d['a16']
    k=[i for i,t in enumerate(L) if t is not None and split(t) and split(t)[0]=='58']
    S.append(('a16',L[:k[0]-1] if k else L[:-4])); return S
def rest(R):
    n=len(held(R)[-1][1]); return [('a16',dict(R)['a16'][n:])]+[r for r in R if r[0] not in {f'a{i:02d}' for i in range(1,17)}]
