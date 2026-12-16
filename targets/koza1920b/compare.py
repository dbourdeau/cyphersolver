"""Test the withheld part with a fixed alphabet. Supply DVP II for the row refits."""
from functools import lru_cache
from pathlib import Path
import gzip
import hashlib
import itertools
import random
import re
import sys
import numpy as np
from replay import D, key, letters, primary

test = key['test']
seq = primary(D/'texts'/test['document'])[2*(test['first_group']-1):]
fold = str.maketrans('ёйъэ', 'еиье')
raw = ''.join(letters.get(p, '.') for p in seq).translate(fold)


def vocabulary(text):
    s = re.sub('[^а-я]', '', text.lower().translate(fold))
    return {s[i:i+4] for i in range(len(s)-3)}


def score(s):
    return sum(s[i:i+4] in grams for i in range(len(s)-3))


def fixed():
    # Sort by the original matrix labels to repeat the seeded permutations.
    first = key.get('first_digit_to_A', {})
    codes = sorted(set(seq) & letters.keys(), key=lambda p: first.get(p[0], p[0])+p[1])
    observed = score(raw)
    print(test['document'], 'from group', test['first_group'], 'fixed hits', observed,
          'of', sum(max(0,len(r)-3) for r in raw.split('.')))
    for mode in (0,1):
        rng = random.Random(test['seed']+mode)
        hits = []
        for _ in range(10000):
            if mode == 0:
                v = [letters[p].translate(fold) for p in codes]
                rng.shuffle(v)
                k = dict(zip(codes,v))
                trial = ''.join(k.get(p,'.') for p in seq)
            else:
                v = list(raw.replace('.',''))
                rng.shuffle(v)
                it = iter(v)
                trial = ''.join(next(it) if c!='.' else c for c in raw)
            hits.append(score(trial))
        print(('labels','positions')[mode], 'max', max(hits), 'at least fixed', sum(x>=observed for x in hits), 'of', len(hits))


sample = D.parents[0]/'stomoniakov1921/ru_wiki_corpus.txt.gz'
grams = vocabulary(gzip.decompress(sample.read_bytes()).decode('utf-8'))
fixed()
if len(sys.argv)==1:
    sys.exit(0)

# Sensitivity check with Dokumenty vneshnei politiki SSSR, vol. II.
data = Path(sys.argv[1]).read_bytes().replace(b'\r', b'')
print('DVP II SHA256',hashlib.sha256(data).hexdigest())
grams = vocabulary(data.decode('utf-8'))
# Free all row assignments, keeping the second digit fixed. Include a sixth
# candidate row for ъ, even in B where its label is unknown. Never use this
# extra row in the published reading or in the fixed-key test.
table = dict(letters)
if key['setting']=='B':
    table['x5']='ъ'
rows = sorted({p[0] for p in table})
keys = np.array(list(itertools.permutations(range(10), len(rows))), dtype=np.uint8)
masks = {(str(x),r):int.from_bytes(np.packbits(keys[:,j]==x,bitorder='little'),'little')
         for j,r in enumerate(rows) for x in range(10)}
options = {str(u):[(r,c.translate(fold)) for (r,v),c in table.items() if v==str(u)] for u in range(10)}


@lru_cache(None)
def eligible(units):
    return [tuple(r for r,_ in choice) for choice in itertools.product(*(options[u] for u in units))
            if ''.join(c for _,c in choice) in grams]


def best(pairs):
    # Each bit is one of 151,200 row assignments. Add the hit masks bitwise.
    planes = [0]*8
    for window in zip(pairs,pairs[1:],pairs[2:],pairs[3:]):
        if not ''.join(window).isdigit():
            continue
        tens,units = zip(*window)
        hits = 0
        for choice in eligible(units):
            if any((tens[i]==tens[j]) != (choice[i]==choice[j]) for i in range(4) for j in range(i)):
                continue
            m = masks[tens[0],choice[0]]
            for j in range(1,4):
                m &= masks[tens[j],choice[j]]
            hits |= m
        j = 0
        while hits:
            hits,planes[j] = hits & planes[j],hits ^ planes[j]
            j += 1
    winners = (1<<len(keys))-1
    n = 0
    for bits in reversed(planes):
        n *= 2
        if winners & bits:
            winners &= bits
            n += 1
    return n


rng = random.Random(19200925 + (key['setting']=='B'))
frozen = score(raw)
real = best(seq)
print(len(keys),'row assignments, fixed',frozen,'best',real)
for mode in ('group','row'):
    scores = []
    for _ in range(999):
        if mode=='group':
            groups = list(zip(seq[::2],seq[1::2]))
            groups = rng.sample(groups,len(groups))
            mixed = [p for pair in groups for p in pair]
        else:
            pools = {x:[p for p in seq if p[0]==x and p.isdigit()] for x in '0123456789'}
            for pool in pools.values():
                rng.shuffle(pool)
            mixed = [pools[p[0]].pop() if p.isdigit() else p for p in seq]
        scores.append(best(mixed))
    print(mode, 'max',max(scores),'at least best',sum(n>=real for n in scores),
          'at least fixed',sum(n>=frozen for n in scores),'of',len(scores))
