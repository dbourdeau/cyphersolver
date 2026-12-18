from layout import *
from itertools import permutations
def matching(mode,T,M):
    edges={}
    for name,v in zip(labels,M):
        edges[name]=[]
        for j,t in enumerate(T):
            z=t[:4]if mode.startswith('four')else t
            if mode.endswith('strict'):ok=any(z[k:k+len(v)]==v for k in range(len(z)))
            elif mode.endswith('forward'):ok=lcs(z,v)==len(v)
            elif mode.endswith('rev'):ok=max(lcs(z,v),lcs(z,v[::-1]))==len(v)
            else:ok=Counter(z)>=Counter(v)
            if ok:edges[name].append(j+1)
    masks={0}
    for rows in edges.values():masks|={s|1<<i for s in masks for i in rows}
    return dict(max_pairs=max(mask.bit_count()for mask in masks),edges=edges)
def years_scan(T):
    # Cover all four-digit year prefixes in [1800,1999], allowing variable start positions.
    # Each row must have room for the two following digits.
    results={}
    for mode in ['left','right']:
        t=[r if mode=='left'else r[::-1]for r in T]
        xs=sorted(set(sum(t,[])))
        sets=[set(zip(r[:-3],r[1:-2])) for r in t]
        candidates=[]
        for a in xs:
            for b,c in combinations([i for i in xs if i!=a],2):
                count=[i+1 for i,s in enumerate(sets) if (a,b)in s or (a,c)in s]
                candidates.append((len(count),[a,b,c],count))
        candidates.sort(reverse=True)
        results[mode]=dict(maximum=candidates[0][0],examples=candidates[:3])
    return results
if __name__=='__main__':
    data=[]
    for T,M in variants():
        x={k:matching(k,T,M) for k in ['four_strict','full_strict','four_forward','full_forward','four_rev','full_rev','four_any','full_any']}
        x['year']=years_scan(T)
        data.append(x)
    for k in data[0]:
        if k=='year':
            for j in ('left','right'):print(j,set(d[k][j]['maximum']for d in data))
        else:
            print(k,set(t[k]['max_pairs']for t in data),data[0][k]['edges'])
    Path('tags.json').write_text(json.dumps(data,indent=1))
