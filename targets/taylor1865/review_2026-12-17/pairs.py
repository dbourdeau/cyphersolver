"""Two-group consistency test. Only the selected ciphertext and dictionary define the keys."""
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path
from random import Random
import sys
from phase import BASE, lexicon, apply

PLAN = '7df10b384cc51305f412ce51e718082bd7649555cec6d9c7ded69fc382fabdc6'
LENGTHS = [7,3,4,3,4,4,3,4,7,2,9,7,4,2,5,4,1,5,8,10,6,5]
CONTROL = 'WITHOUT HIS LAST TWO DAYS ONLY ONE ROAD LEADING TO POSITIONS BETWEEN THEM OF UNTIL NOON A TRAIN MARCHING DESTROYING TROOPS NORTH'
CONTROL_KEY = 'HISTORYOFTHEWAR'
SITES = [sum(LENGTHS[:i]) for i in range(len(LENGTHS))]
SHIFTS = [[5*((offset+j)%15) for j in range(n)] for offset,n in zip(SITES,LENGTHS)]
MASK = [sum(31<<b for b in bits) for bits in SHIFTS]
PAIRS = [(i,j) for i,j in combinations(range(len(MASK)),2) if MASK[i]|MASK[j]==(1<<75)-1]


def letters(key):
    return ''.join(chr(65+((key>>(5*i))&31)) for i in range(15))


def fragments(cipher,lex):
    # Five bits per letter of the derived key. Only the positions occupied by
    # this group are used. At most one word per distinct key fragment.
    return [{sum(((ord(c)-w)%26)<<s for c,w,s in zip(cipher[start:start+n],word,bits))
             for word in lex[n]} for start,n,bits in zip(SITES,LENGTHS,SHIFTS)]


def join(f,i,j):
    shared=MASK[i]&MASK[j]
    table=defaultdict(list)
    for x in f[i]:
        table[x&shared].append(x)
    for y in f[j]:
        for x in table.get(y&shared,()):
            yield x|y


def best(cipher,lex,verbose=False):
    f=fragments(cipher,lex)
    result=set()
    for i,j in PAIRS:
        others=[(m,choices) for t,(m,choices) in enumerate(zip(MASK,f)) if t!=i and t!=j]
        hist=Counter()
        keys=set()
        top=-1
        for k in join(f,i,j):
            score=0
            for m,w in others:
                if k&m in w:
                    score+=1
            if not verbose:
                top=max(top,score)
                continue
            hist[score]+=1
            if score>=top:
                if score>top:
                    keys=set()
                top=score
                keys.add(k)
            result.add((score,k))
        if verbose:
            print('Sources',i+1,j+1,'keys',sum(hist.values()),'scores',sorted(hist.items()),
                  'best',top,'ties',len(keys),'examples',sorted(letters(k) for k in keys)[:2])
        else:
            result.add((top,0))
    if not verbose:
        return max(result)[0]
    ranking=sorted(result,reverse=True)
    p,k=ranking[0]
    won=letters(k)
    plain=apply(cipher,won)
    good=[i+1 for i,(m,w) in enumerate(zip(MASK,f)) if k&m in w]
    print('Distinct keys',len(ranking),'best',p,won,'ties',sum(x==p for x,_ in ranking),
          'runner-up',ranking[1][0],letters(ranking[1][1]))
    print('Raw',' '.join(plain[i:i+n] for i,n in zip(SITES,LENGTHS)))
    print('Matched groups including sources',good)
    assert len(good)==p+2
    return p,won,ranking[1][0]


def main(folder):
    assert sha256((BASE/'pairs-plan.md').read_bytes()).hexdigest()==PLAN
    assert list(map(len,CONTROL.split()))==LENGTHS and len(CONTROL_KEY)==15
    words=lexicon(folder)
    lex=defaultdict(list)
    for w,n in words.items():
        if n>=10 and (len(w)>1 or w in ('A','I','O')) and len(w) in LENGTHS:
            lex[len(w)].append(w.encode('ascii'))
    print('Vocabulary by length',sorted((n,len(t)) for n,t in lex.items()))
    print('Constructed control',CONTROL_KEY)
    p,key,q=best(apply(CONTROL.replace(' ',''),CONTROL_KEY,direction=1),lex,True)
    ok=p>q and key==CONTROL_KEY
    txt=(BASE.parent/'blind_2026-11-15/rally_key/verification/agreement.txt').read_text()
    for line in txt.splitlines()[:4]:
        label,n,cipher=line.split()
        assert int(n)==len(cipher)==sum(LENGTHS)
        print(label)
        p,key,q=best(cipher,lex,True)
        rng=Random(681)
        controls=Counter(best(''.join(rng.sample(cipher,len(cipher))),lex) for _ in range(100))
        print('100 shuffled maxima',sorted(controls.items()))
        ok &= key=='RALLYTOTHEFRONT' and p>max(q,max(controls))
    print('Met plan',ok)


if __name__=='__main__':
    main(Path(sys.argv[1]))
