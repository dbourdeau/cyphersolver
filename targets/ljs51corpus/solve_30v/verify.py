"""Checks on the 30v.7 reading.
1. The clear line of 30v l.5 (الشيخ من وسط نجد لا من الاكناف) against groups 1-7: word lengths, and whether it takes
   the signs as a substitution (how many sign = letter conflicts) on the old and on the re-read transcription.
2. The key that the seven crib words give, applied to groups 8-20: how many of their signs it fixes, and the text.
3. The full key: letters per sign, signs per letter, and the n-gram score of the reading against the annealer's best."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
import chain, chain_v2
from chain_v2 import CRIB, KEY


def crib_fit(groups):
    k, bad, n = {}, 0, 0
    for g, w in zip(groups, CRIB):
        assert len(g) == len(w), (g, w)
        for s, c in zip(g, w):
            n += 1
            if k.setdefault(s, c) != c: bad += 1
    rev = {}
    for s, c in k.items(): rev.setdefault(c, []).append(s)
    return k, bad, n, {c: v for c, v in rev.items() if len(v) > 1}


print('crib word lengths', [len(w) for w in CRIB], '| cipher groups 1-7', [len(g) for g in chain_v2.GROUPS[:7]])
for name, ch in (('old transcription (chain.py)', chain), ('re-read (chain_v2.py)', chain_v2)):
    k, bad, n, homo = crib_fit(ch.GROUPS)
    print(f'{name}: {n - bad} of {n} crib letters consistent, {bad} conflicts; letters with two signs: {homo}')
k, _, _, _ = crib_fit(chain_v2.GROUPS)
rest = chain_v2.GROUPS[7:20]   # the 13 groups of f. 30v after the crib; groups 21-23 are on f. 4r
tot = sum(len(g) for g in rest); known = sum(s in k for g in rest for s in g)
print(f'crib key ({len(k)} signs) on groups 8-20: {known} of {tot} signs fixed')
print('  ' + ' '.join(''.join(k.get(s, '·') for s in g) for g in rest))
text = ' '.join(''.join(KEY[s] for s in g) for g in chain_v2.GROUPS)
print('full reading:', text)
print("equal to the compiler's solution on 4r l.4-7:", text == chain_v2.SOLUTION_4R)
rev = {}
for s, c in KEY.items(): rev.setdefault(c, []).append(s)
print('signs', len(KEY), 'letters', len(rev), '| letters with two signs:', {c: v for c, v in rev.items() if len(v) > 1})
from collections import Counter
cnt = Counter(chain_v2.SEQ)
print('signs occurring once:', sorted(s for s in cnt if cnt[s] == 1))
try:
    from lang import lm
    m = lm.load('ar-classical-poetry')
    pad = ' ' * (m.order - 1)
    print('n-gram log-prob of the reading: %.2f (the annealer on the old transcription reached -220.14)' % m.score(pad + text + ' '))
except Exception as e:
    print('lm not available:', e)
