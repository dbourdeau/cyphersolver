"""Exploratory check. Withhold the entire ADDITIONAL group from fitting and scoring."""
from itertools import product
from pathlib import Path
import sys
from collections import defaultdict
from pairs import (BASE, SITES, MASK, LENGTHS, fragments, letters, apply, join, lexicon)


def check(cipher, lex):
    f = fragments(cipher, lex)
    a = set(join(f, 11, 20))
    b = set(join(f, 12, 21))
    mask = MASK[11] | MASK[20] | MASK[12] | MASK[21]
    missing = [i for i in range(15) if not (mask >> (5*i)) & 31]
    print('Groups 12 + 21', len(a), '13 + 22', len(b), 'unknown residues', missing)
    assert missing == [2, 3, 4]
    left = [i for i in range(22) if i not in (10, 11, 12, 19, 20, 21)]
    vocab = {w.decode() for items in lex.values() for w in items}
    top = [-1, -1]
    wins = [[], []]
    repeated = []
    split_count = 0
    for x,y in product(sorted(a), sorted(b)):
        partial = letters(x | y)
        print('Partial',partial[:2]+'???'+partial[5:])
        for u,v,w in product(range(26),repeat=3):
            k = x | y | (u<<10) | (v<<15) | (w<<20)
            score = sum((k & MASK[i]) in f[i] for i in left)
            key = letters(k)
            t = apply(cipher[SITES[10]:SITES[11]], key, SITES[10])
            valid = (t in vocab or any(t[:p] in vocab and t[p:] in vocab for p in range(1,len(t))))
            if valid:
                split_count += 1
                for cut in range(1, len(t)):
                    if t[:cut] not in vocab or t[cut:] not in vocab:
                        continue
                    for j in (11,12,20,21):
                        word = apply(cipher[SITES[j]:SITES[j]+LENGTHS[j]],key,SITES[j])
                        if word in (t[:cut],t[cut:]):
                            repeated.append((key,t[:cut],t[cut:],j+1,word))
            for i in range(1+int(valid)):
                if score > top[i]:
                    wins[i].clear()
                    top[i] = score
                if score == top[i]:
                    wins[i].append(key)
    print('Group 11 valid',split_count,'with repeated source word',len(repeated),repeated[:10])
    for n,group in enumerate(wins):
        print('Require group 11 as one or two words',bool(n),'best',top[n],'of',len(left),
              'ties',len(group),'sample',group[:5])
        if len(group)==1:
            result=apply(cipher,group[0])
            for i in (10,19):
                print('Predict',i+1,result[SITES[i]:SITES[i]+LENGTHS[i]])


def main(folder):
    words = lexicon(folder)
    lex = defaultdict(list)
    for w,n in words.items():
        if n>=10 and (len(w)>1 or w in ('A','I','O')) and len(w) in LENGTHS:
            lex[len(w)].append(w.encode('ascii'))
    path=BASE.parent/'blind_2026-11-15/rally_key/verification/agreement.txt'
    for line in path.read_text().splitlines()[:4]:
        name,length,cipher=line.split()
        print(name)
        check(cipher,lex)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
