"""Exact upper-bound search over arbitrary period-15 keys for the 22 lower groups."""
from collections import defaultdict,Counter
from pathlib import Path
import sys
from pairs import (BASE, LENGTHS, SITES, MASK, CONTROL, CONTROL_KEY, apply, letters,
                   lexicon, fragments)

FULL=(1<<75)-1


def test(cipher,lex,expected,weights,extra=0,expand=False):
    f=fragments(cipher,lex)
    known=sum((ord(c)-65)<<(5*i) for i,c in enumerate(expected))
    def score(k):
        return sum(w for m,options,w in zip(MASK,f,weights) if k&m in options)
    goal=score(known)+extra
    print('Threshold',goal)
    # A qualifying key contains mutually consistent fragments whose weights
    # sum to at least goal. Represent each domain as a Python bit set.
    values=list(map(sorted,f))
    pairs={}
    for i,row in enumerate(values):
        for j,other in enumerate(values):
            m=MASK[i]&MASK[j]
            if m and i!=j:
                d=defaultdict(int)
                for k,v in enumerate(other):
                    d[v&m]|=1<<k
                pairs[i,j]=[d.get(v&m,0) for v in row]
    calls=Counter()
    hits=set()
    def visit(k,mask,need,domains):
        if sum(weights[j] for j in domains)<need:
            return
        if need<=0:
            hits.add((mask,k))
            return
        calls[need]+=1
        if mask==FULL:
            if sum(weights[i] for i in domains if k&MASK[i] in f[i])>=need:
                hits.add((mask,k))
            return
        # Choose a small domain, accounting for the available weight.
        i=min(domains,key=lambda j:domains[j].bit_count()/weights[j]**3)
        options=domains.pop(i)
        visit(k,mask,need,dict(domains))
        overlap=[(j,d,pairs[i,j]) for j,d in domains.items() if (i,j) in pairs]
        budget=sum(weights[j] for j in domains)+weights[i]-need
        while options:
            bit=options&-options
            options-=bit
            a=bit.bit_length()-1
            child=domains.copy()
            spare=budget
            for j,d,allowed in overlap:
                remains=d&allowed[a]
                if remains:
                    child[j]=remains
                else:
                    del child[j]
                    spare-=weights[j]
                    if spare<0:
                        break
            else:
                visit(k|values[i][a],mask|MASK[i],need-weights[i],child)
    visit(0,0,goal,{i:(1<<len(row))-1 for i,row in enumerate(values)})
    print('Visited',sum(calls.values()),'hits',len(hits))
    by_missing=Counter((75-mask.bit_count())//5 for mask,k in hits)
    print('Patterns by unknown positions',sorted(by_missing.items()))
    if expand and max(by_missing,default=0)>0:
        from itertools import product
        full=set()
        for mask,k in hits:
            open_sites=[5*j for j in range(15) if not mask&(1<<(5*j))]
            for v in product(range(26),repeat=len(open_sites)):
                full.add((FULL,k|sum(a<<b for a,b in zip(v,open_sites))))
        hits=full
    elif max(by_missing,default=0)>0:
        # Never treat partial-key patterns as distinct keys. Rerun at a
        # higher threshold until all qualifying patterns are full keys.
        return test(cipher,lex,expected,weights,extra+1)
    results=defaultdict(list)
    for mask,k in sorted(hits):
        assert mask==FULL
        results[score(k)].append(letters(k))
    print('Exact scores',sorted((n,len(t)) for n,t in results.items()))
    assert results
    assert expected in results[score(known)] or goal>score(known)
    print('Expected at maximum',expected in results[max(results)])
    for key in results[max(results)][:3]:
        print(key,' '.join(apply(cipher[i:i+n],key,i) for i,n in zip(SITES,LENGTHS)))
    if expand:
        return results
    return score(known),max(results),len(results[max(results)])


if __name__=='__main__':
    lex=defaultdict(list)
    for w,n in lexicon(Path(sys.argv[1])).items():
        if n>=10 and (len(w)>1 or w in ('A','I','O')) and len(w) in LENGTHS:
            lex[len(w)].append(w.encode('ascii'))
    path=BASE.parent/'blind_2026-11-15/rally_key/verification/agreement.txt'
    for mode,weights in [('Groups',[1]*22),('Letters',LENGTHS)]:
        print(mode)
        test(apply(CONTROL.replace(' ',''),CONTROL_KEY,direction=1),lex,CONTROL_KEY,weights)
        results={}
        for line in path.read_text().splitlines()[:4][::-1]:
            name,n,cipher=line.split()
            print(name)
            results[name]=test(cipher,lex,'RALLYTOTHEFRONT',weights)
        if mode=='Letters':
            # The other three readings together can gain only a limited
            # number of letters above the proposed key. Can B1 lose this
            # many to any competitor?
            gain=sum(high-current for label,(current,high,_) in results.items() if label!='B1')
            print('Maximum gain outside B1',gain)
            b1=next(s.split()[2] for s in path.read_text().splitlines() if s.startswith('B1 '))
            test(b1,lex,'RALLYTOTHEFRONT',weights,-gain)
            print('Sum for proposed key',sum(row[0] for row in results.values()))
