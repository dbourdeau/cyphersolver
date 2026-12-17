"""Does retaining a mark help a fitted binary partition transfer across faces?"""
from collections import defaultdict
from itertools import pairwise
from random import Random

from novel_edges import current, fit, letters


def compare(train, test, unit, by_type, oracle=None, trials=9999):
    classes = fit(train)
    if oracle is not None:
        classes = {s:oracle[s] for s in classes}
    familiar = {frozenset((x,y)) for line in train for x,y in pairwise(line)
                if x in classes and y in classes}
    coarse = {frozenset(unit[x] for x in pair) for pair in familiar}
    supported = [(s,i,j) for i,line in enumerate(test)
                 for j,s in enumerate(line) if s in classes]
    index = {(i,j):k for k,(_,i,j) in enumerate(supported)}
    groups = defaultdict(list)
    for k,(s,i,j) in enumerate(supported):
        groups[unit[s]].append(k)
    if by_type:
        groups = {u:list(dict.fromkeys(supported[k][0] for k in g))
                  for u,g in groups.items()}
        bits = classes
    else:
        bits = [classes[s] for s,_,_ in supported]
    pools = [g for g in groups.values() if len({bits[k] for k in g})>1]
    free = {k for g in pools for k in g}
    edges = [[],[],[]]
    for k,(s,i,j) in enumerate(supported):
        t = index.get((i,j+1))
        if t is None:
            continue
        other = supported[t][0]
        if s == other:
            continue
        edge = (s,other) if by_type else (k,t)
        if free.isdisjoint(edge):
            continue
        pair = frozenset((s,other))
        group = frozenset((unit[s],unit[other]))
        category = 0 if pair in familiar else 1 if group in coarse else 2
        edges[category].append(edge)
    print('variable groups, units',len(pools),len(free))

    def score(a):
        hits = [sum(a[k]!=a[t] for k,t in group) for group in edges]
        return hits + [sum(hits[1:]),sum(hits)]

    observed = score(bits)
    rng = Random(733)
    results = []
    for _ in range(trials):
        a = bits.copy()
        for pool in pools:
            perm = [bits[k] for k in pool]
            rng.shuffle(perm)
            for k,b in zip(pool,perm):
                a[k] = b
        results.append(score(a))
    names = ('seen','coarse only','neither','new full','all')
    sizes = [len(g) for g in edges]
    sizes += [sum(sizes[1:]),sum(sizes)]
    for label,size,n,scores in zip(names,sizes,observed,zip(*results),strict=True):
        print(label,n,size,round(sum(scores)/trials,2),sum(s>=n for s in scores))


if __name__=='__main__':
    full = current(5)
    for col,label in ((6,'base'),(7,'mark')):
        units = current(col)
        mapping = {}
        for a,b in zip(full,units,strict=True):
            for line,other in zip(a,b,strict=True):
                for s,unit in zip(line,other,strict=True):
                    if s is not None:
                        previous = mapping.setdefault(s,unit)
                        assert unit is not None and previous==unit
        for f in range(2):
            print('hold',label,'fit','rv'[f])
            for by_type in (False, True):
                print('families' if by_type else 'positions')
                compare(full[f],full[1-f],mapping,by_type)

    cleaned, vowels = letters()
    for name,halves,oracle in [('733',full,None),('734',cleaned,None),
                               ('734 known',cleaned,vowels)]:
        for f in range(2):
            print('unrestricted families',name,'fit',f)
            pool = {s:0 for line in halves[f] for s in line}
            compare(halves[f],halves[1-f],pool,True,oracle)
