"""Can repeated disagreements identify the exceptional signs and sites by themselves?"""
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import sys
from ranking import collect,VOLUMES
from vocab import SLOTS,apply


def evaluate(counts,pairs):
    lex=defaultdict(list)
    for w in counts:
        if len(w)>1 or w in ('A','I'):
            lex[len(w)].append(w)
    budget=7

    @lru_cache(None)
    def choices(sites,offset):
        table=defaultdict(list)
        for w in lex[len(sites)]:
            raw=apply(w,phase=offset,direction=1)
            miss=''.join(c for c,z in zip(raw,sites) if c not in z)
            if len(miss)<=budget and len(set(miss))<=budget//2:
                table[''.join(sorted(miss))].append(w)
        return table

    def solve(tables):
        # Enumerate possible multisets of exceptional signs first, smallest
        # option sets first. No family names, positions or word cribs.
        order=sorted(range(9),key=lambda j:len(tables[j]))
        path=['']*9
        costs=[min(map(len,tables[i])) for i in order]
        eligible=[sorted(tables[i],key=len) for i in order]
        def visit(depth,hist):
            spent=sum(hist.values())
            if depth==9:
                if min(hist.values(),default=2)>=2:
                    yield tuple(path)
                return
            limit=budget-spent-sum(costs[depth+1:])
            for sig in eligible[depth]:
                if len(sig)>limit:
                    break
                new=hist.copy()
                new.update(sig)
                if len(new)>budget//2 or spent+len(sig)+sum(v==1 for v in new.values())>budget:
                    continue
                path[order[depth]]=sig
                yield from visit(depth+1,new)
        yield from visit(0,Counter())

    def best(tables,sigs):
        states={'BROUGHT': (0,1,())}
        for forms in [t[s] for t,s in zip(tables,sigs)]+[['AND']]:
            nxt={}
            for word in forms:
                for u,(n,k,h) in states.items():
                    score=n+int((u,word) in pairs)
                    old,c,example=nxt.get(word,(-1,0,()))
                    if score>old:
                        nxt[word]=score,k,h+(word,)
                    elif score==old:
                        nxt[word]=old,c+k,example
            states=nxt
        return states['AND']

    print('Types',len(counts))
    maxima={}
    counts_by_cost=Counter()
    for g,group in enumerate(SLOTS,5):
        for j in range(1,len(group)+1):
            tables=[]
            offset=14
            for i,sites in enumerate(SLOTS,5):
                slots=tuple(v for k,v in enumerate(sites,1) if (i,k)!=(g,j))
                tables.append(choices(slots,offset))
                offset+=len(slots)
            if not all(tables) or sum(min(map(len,t)) for t in tables)>budget:
                continue
            for sigs in solve(tables):
                missed=''.join(sigs)
                d=len(missed)
                ways=1
                for t,s in zip(tables,sigs):
                    ways*=len(t[s])
                counts_by_cost[d]+=ways
                value,k,h=best(tables,sigs)
                for label in [(d,0),(d,len(set(missed)))]:
                    old,count,lines=maxima.get(label,(-1,0,[]))
                    if value<old:
                        continue
                    if value>old:
                        count,lines=0,[]
                    if len(lines)<4:
                        lines.append((g,j,'/'.join(sigs),k,' '.join(h)))
                    maxima[label]=value,count+k,lines
    print('Paths with every exceptional letter repeated',sorted(counts_by_cost.items()))
    for label,(value,k,lines) in sorted(maxima.items()):
        print('Cost, types (0=any)',label,'best',value,'ties',k)
        for g,j,sigs,n,row in lines:
            print(f' {g}.{j}',sigs,n,row)
    choices.cache_clear()


if __name__=='__main__':
    base=Path(__file__).parent
    files=[line.split() for line in (base/'ranking.sha256').read_text().splitlines()]
    sources=[(f[2:8],digest) for digest,f in files]
    original=set(VOLUMES)|{'014502','014602'}
    for name,subset in [('Previous',[r for r in sources if r[0] in original]),
                        ('Separate',[r for r in sources if r[0] not in original]),('Pooled',sources)]:
        print(name)
        counts,_,pairs=collect(Path(sys.argv[1]),subset)
        evaluate(counts,pairs)
