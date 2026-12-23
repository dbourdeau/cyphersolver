import sys; sys.path.insert(0,sys.argv[1])
from data import *; from codelib import *
from collections import defaultdict
d=defaultdict(lambda: defaultdict(set)); tot={}
for p,t in CT.items():
    gs=[x for x in t.split() if x.strip('?').isdigit() and len(x.strip('?'))>=3 and not (p=='215a' and x=='4300')]
    bad=[g for g in gs if (SYS[p](g) or ('bad',g))[0]=='bad']; print(p,len(gs),'groups; rule violations',bad)
for p,l in PAIRS.items():
    toks={x.strip('?') for x in CT[p].split()}
    for g,v,lv in l:
        if g not in toks: print('pair not in text',p,g,v)
        d[SYS[p](g)][v].add(p+('' if lv=='s' else '~'))
w=sorted(k for k in d if k and k[0]=='w')
vals=[sorted(d[k])[0] for k in w]; ok=set(lis(vals))
print('attested serials',len(w),'in alphabetical order',len(ok)); print('out of order:',[(w[i][1],vals[i]) for i in range(len(w)) if i not in ok])
print('several values:',[(k,list(v)) for k,v in d.items() if len(v)>1])
print('two or more pieces:',sum(len({x.strip('~') for s in v.values() for x in s})>1 for v in d.values()))
AS={'192a','215a','245'}
print('in both writings:',sum(any(x.strip('~') in AS for s in v.values() for x in s) and any(x.strip('~') not in AS for s in v.values() for x in s) for v in d.values()))
print('others',[(k,list(v)) for k,v in d.items() if k and k[0]!='w'])
# inferred
for p,l in INFERRED.items():
    toks={x.strip('?') for x in CT[p].split()}
    for g,v,lv in l:
        if g not in toks: print('inferred not in text',p,g,v); continue
        n=SYS[p](g)
        if n in d: print('inferred already attested',p,g,v,list(d[n]))
        if n[0]=='w':
            lo=max((x[1] for x in w if x[1]<n[1] and w.index(x) in ok),default=None); hi=min((x[1] for x in w if x[1]>n[1] and w.index(x) in ok),default=None)
            a=sorted(d[('w',lo)])[0] if lo else ''; b=sorted(d[('w',hi)])[0] if hi else 'zz'
            if not (le(a,v) and le(v,b)): print('  interval miss',p,g,n[1],v,'between',lo,a,hi,b)
AT=d
for p in CT:
    un=[g for g in CT[p].split() if g.strip('?').isdigit() and len(g.strip('?'))>2 and SYS[p](g) and SYS[p](g) not in d and SYS[p](g)[0]!='n' and not any(g.strip('?')==x[0] for x in INFERRED.get(p,[])) and g!='4300']
    print('no value',p,un)
