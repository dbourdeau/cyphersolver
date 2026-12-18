"""Recover the key using starts only. Geometry and letter assumptions are explicit.
The scan, language models and historical spellings are never used by infer().
"""
from data import P,M,W,F,variants,codes,dot,shape,token,fmt,flat,dump
from string import ascii_uppercase as ABC
from itertools import permutations
from collections import Counter
import math,random
import numpy as np

def family():
    # Keep the nine cells together, vary the position of this block among the four angles.
    for grid in (np.arange(9).reshape(3,3), np.arange(9).reshape(3,3).T):
        for v in (1,-1):
            for h in (1,-1):
                cells=grid[::v,::h].flatten().tolist()
                for angles in permutations(range(9,13)):
                    for cut in range(5):
                        order=list(angles[:cut])+cells+list(angles[cut:])
                        for dots in permutations(range(3),2):
                            yield tuple(token(i,d) for i in order for d in dots)

KEYS=tuple(family())
assert len(KEYS)==len(set(KEYS))==5760
def first(row,drop):
    return next((x for x in row if dot(x)!=drop),None)

def infer(lines,indices=range(9)):
    """Input is a dict or list indexed by the original line number minus one.
    Does not inspect non-training rows, margins, names or language scores.
    """
    starts={d:{i:first(lines[i],d) for i in indices} for d in range(3)}
    return [k for k in KEYS if all(k[i]==starts[3-dot(k[0])-dot(k[1])][i] for i in indices)]

def decrypt(key,row):
    tab=dict(zip(key,ABC))
    return ''.join(tab.get(x,'') for x in row)

def link(lines,margins):
    options=[]
    for keep in range(1,8):
        def read(row):
            return [x for x in row if keep & 1<<dot(x)]
        tags=[read(m) for m in margins]
        heads=[read(r)[:1] for r in lines]
        if all(len(g)==1 for g in tags) and len(set(flat(tags)))==len(tags) and sorted(tags)==sorted(heads):
            options.append(dict(dots=[d for d in range(3) if keep & 1<<d],
                   assignment=[tags.index(v) for v in heads],ids=flat(heads)))
    return options

def trial():
    winners=infer(P)
    assert len(winners)==1
    key=winners[0]
    byline=[decrypt(key,r) for r in P]
    byside=[decrypt(key,r) for r in M]
    matches=link(P,M)
    assert len(matches)==1
    m=matches[0]
    omit=[]
    for i in range(9):
        known={j:r for j,r in enumerate(P) if j!=i}
        choices=infer(known,list(known))
        predicted=sorted({k[i] for k in choices})
        omit.append(dict(line=i+1,candidates=len(choices),predicted=predicted,
              actual=first(P[i],2),group=codes[m['assignment'][i]]))
    swap=[]
    for tag,lines,margins in variants():
        assert link(lines,margins)==matches and infer(lines)==winners
        swap.append(dict(variant=tag,lines=[decrypt(key,r)for r in lines],margins=[decrypt(key,r)for r in margins]))
    # A reassignment check conditional on the observed set of initial signs.
    valid=[]
    for k in KEYS:
        d=3-dot(k[0])-dot(k[1])
        a=[first(r,d) for r in P]
        if sorted(a)==sorted(k[:9]):
            valid.append([a.index(v)+1 for v in k[:9]])
    # Circular shifts preserve neighbours, check how often first non-double sign fits any tag,
    # even if all the line/label pairings may be rearranged. Exact permanent of the counts.
    ways={0:1}
    for r in P:
        count=Counter(first(r[i:]+r[:i],2)for i in range(len(r)))
        nxt=Counter()
        for mask,n in ways.items():
            for j,c in enumerate(m['ids']):
                if not mask&(1<<j):nxt[mask|(1<<j)]+=n*count[c]
        ways=nxt
    rotations=dict(any_order=ways[511],total=math.prod(map(len,P)))
    # Synthetic test: arbitrary payloads, different geometries, matching row lengths and filler positions.
    rng=random.Random(1040787)
    control=Counter()
    for _ in range(120):
        k=rng.choice(KEYS)
        gap=3-dot(k[0])-dot(k[1])
        truth=[];t=[]
        for i,r in enumerate(P):
            s=ABC[i]+''.join(rng.choices(ABC,k=sum(dot(x)!=2 for x in r)-1))
            it=iter(s)
            t.append([token(rng.randrange(13),gap) if dot(x)==2 else k[ABC.index(next(it))] for x in r])
            truth.append(s)
        found=infer(t)
        control['trials']+=1
        control['truth_included']+=int(k in found)
        control['unique']+=int(len(found)==1)
        control['all_letters_correct_unique']+=int(len(found)==1 and [decrypt(found[0],r)for r in t]==truth)
    return dict(search_space=len(KEYS),winners=len(winners),key=key,
         lines=byline,margins=byside,link=m,leave_one_out=omit,
         rotations=rotations,orders_with_ABC=len({tuple(v)for v in valid}),orders=valid,
         synthetic=dict(control),variants=swap)
if __name__=='__main__':
    a=trial()
    dump('alphabet.json',a)
    for k,v in a.items():
        if k not in ('variants','orders'):print(k,v)
