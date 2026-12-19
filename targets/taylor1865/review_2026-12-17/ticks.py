"""Transfer all definite November tick decisions to each stream, without using their expected letters."""
from collections import defaultdict
from pathlib import Path
import csv
import sys
from global_key import test
from pairs import BASE,LENGTHS,lexicon

if __name__=='__main__':
    lex=defaultdict(list)
    for w,n in lexicon(Path(sys.argv[1])).items():
        if n>=10 and (len(w)>1 or w in ('A','I','O')) and len(w) in LENGTHS:
            lex[len(w)].append(w.encode('ascii'))
    folder=BASE.parent/'blind_2026-11-15/rally_key/verification'
    tiles=folder/'tick_check'
    where={a:int(b)-1 for a,b in (s.split() for s in (tiles/'tick_key.tsv').read_text().splitlines())}
    with (tiles/'tick_classification.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    known={where[r['tile']]:r['letter'] for r in rows if r['tick'] in ('present','absent')}
    print('Resolved sites (one-based)',sorted((i+1,v) for i,v in known.items()))
    assert len(known)==12
    for line in (folder/'agreement.txt').read_text().splitlines()[:4]:
        name,n,cipher=line.split()
        print(name,'changes',sorted((i+1,cipher[i],c) for i,c in known.items() if cipher[i]!=c))
        text=''.join(known.get(i,c) for i,c in enumerate(cipher))
        for label,weights in [('Groups',[1]*22),('Letters',LENGTHS)]:
            print(label)
            test(text,lex,'RALLYTOTHEFRONT',weights)
