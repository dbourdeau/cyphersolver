"""Bound every competitor by its necessary B1 score before evaluating all four."""
from collections import Counter,defaultdict
from pathlib import Path
import sys
from global_key import test
from pairs import BASE, LENGTHS, MASK, fragments, lexicon

if __name__=='__main__':
    lex=defaultdict(list)
    for w,n in lexicon(Path(sys.argv[1])).items():
        if n>=10 and (len(w)>1 or w in ('A','I','O')) and len(w) in LENGTHS:
            lex[len(w)].append(w.encode('ascii'))
    path=BASE.parent/'blind_2026-11-15/rally_key/verification/agreement.txt'
    data={r.split()[0]:r.split()[2] for r in path.read_text().splitlines()[:4]}
    sets={name:fragments(c,lex) for name,c in data.items()}
    for label,weights,gain in [('Groups',[1]*22,3),('Letters',LENGTHS,4)]:
        # The gains come from the separate maxima in global_key.out.
        print(label,'Maximum possible gain on helper A, helper B and B2',gain)
        expected='RALLYTOTHEFRONT'
        pool=test(data['B1'],lex,expected,weights,-gain,expand=True)
        hist=Counter()
        best=[]
        for score,keys in pool.items():
            for key in keys:
                k=sum((ord(c)-65)<<(5*i) for i,c in enumerate(key))
                values={name:sum(w for w,m,row in zip(weights,MASK,f) if (k&m) in row)
                        for name,f in sets.items()}
                assert values['B1']==score
                total=sum(values.values())
                hist[total]+=1
                best.append((total,key,values))
        print('Qualifying B1 keys',len(best),'combined scores',sorted(hist.items()))
        for row in sorted(best,reverse=True)[:5]:
            print(row)
