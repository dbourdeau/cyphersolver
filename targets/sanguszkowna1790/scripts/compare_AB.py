import sys, difflib
sys.path.insert(0, __file__.rsplit('/',1)[0])
from parse_tr import parse
A={}; [A.update(parse(p)) for p in sys.argv[1:3]]
B=parse(sys.argv[3])
alias={'P3RL4':'P3RRa','P3RL5':'P3RRb'}
def norm(t):
    t=t.replace('K','L')  # lambda family merged for the agreement count (see notes)
    return t
tot=agree=0; diffs=[]
for la,wa in A.items():
    lb=alias.get(la,la); wb=B.get(lb,[])
    sa=[norm(t) for w in wa for t in w+['|']]; sb=[norm(t) for w in wb for t in w+['|']]
    sm=difflib.SequenceMatcher(None,sa,sb,autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        a=[x for x in sa[i1:i2] if x!='|']
        if op=='equal': agree+=len(a)
        else: diffs.append((la,op,' '.join(sa[i1:i2]),' '.join(sb[j1:j2])))
    tot+=sum(len(w) for w in wa)
print('signs in A',tot,'agreeing positions (K merged into L)',agree, '%.1f%%'%(100*agree/tot))
for d in diffs: print(d)
