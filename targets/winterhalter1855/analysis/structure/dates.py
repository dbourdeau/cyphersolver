"""Injective numeric serial checks on the two transcriptions. Bounds and
anchors selected to test hypotheses, not as evidence for dates of the marks."""
from layout import *
def pivot(t):
    return next((i for i in range(len(t)-1) if t[i:i+2]==[43,34]),None)
def distance(t):
    i=pivot(t)
    return (len(t)-i-2) if i!=None else None
def check(T):
    k=[(i,pivot(t))for i,t in enumerate(T)if pivot(t)!=None]
    base=[t for i,t in enumerate(T)if pivot(t)!=None]
    groups={}
    for anchor in ['start','pair','end']:
        lengths=range(0,min(map(len,T))-3)if anchor=='start' else range(-min(map(len,T)),-3) if anchor=='end' else range(-min(j for i,j in k),min(len(T[i])-j for i,j in k)-3)
        trials=[]
        for off in lengths:
            rows=[t[off:off+4] if off!=-4 else t[-4:]for t in T]if anchor!='pair' else [T[i][off+j:off+j+4] for i,j in k]
            alph=len(set(sum(rows,[])))
            trials.append(dict(offset=off,symbols=alph,rows=len(rows),first=len(set(r[0]for r in rows)),last=len(set(r[-1]for r in rows)),possible=alph<=10 and (len(set(r[0]for r in rows))==1 or len(set(r[-1]for r in rows))==1)))
        groups[anchor]=trials
    return groups
def anyyear(T):
    # For single-sign digits and 1800..1999 inclusive, at least one of two
    # common bigrams (1-8,1-9) must occur in every row, in this order or reverse.
    candidates=[]
    for reverse in [False,True]:
        sets=[set(zip(t,t[1:]))for t in ([t[::-1] for t in T]if reverse else T)]
        for one in set(sum(T,[])):
            for eight,nine in combinations(sorted(set(b for u in sets for a,b in u if a==one and b!=a)),2):
                counts=[(one,eight) in u or (one,nine) in u for u in sets]
                candidates.append((sum(counts),one,eight,nine,reverse,[j+1 for j,t in enumerate(counts)if t]))
    return sorted(candidates,reverse=True)
def digits_in(T,n):
    return sorted(set(sum((t[pivot(t):pivot(t)+n]for t in T if pivot(t)!=None),[])))
def validate():
    t=[[65,66]+list(map(int,str(year)))+[82] for year in [1812,1820,1873,1901,1924,1956,1965,1988,1990]]
    assert anyyear(t)[0][0]==len(t) and anyyear([a[::-1]for a in t])[0][0]==len(t)
    assert any(i['possible'] for i in check0(t))
def check0(t):
    # no pair required for the fixed-width test
    for i in range(min(map(len,t))-3):
        a=[r[i:i+4] for r in t]
        yield dict(possible=len(set(sum(a,[])))<=10 and (len(set(r[0] for r in a))==1 or len(set(r[-1]for r in a))==1))
if __name__=='__main__':
    validate()
    results=[]
    for v,(T,M) in enumerate(variants()):
        k=check(T)
        if v==0:
            print(*[(a,len(k[a]),min(t['symbols']for t in k[a]),[t for t in k[a]if t['possible']]) for a in k])
            print('distinct at pair',digits_in(T,4))
            print(anyyear(T)[:6])
            print('date with separators or arbitrary first digit excluded from test')
        results.append(dict(fixed=k,starting=digits_in(T,4),prefixes=anyyear(T)[:6]))
    Path('dates.json').write_text(json.dumps(results,indent=1))
