"""The second copy of f. 73v (second_copy.txt) against the reading, by which places carry the same sign. Written after both were known.
Run from this folder: python3 compare.py"""
import random
from collections import Counter, defaultdict
from itertools import combinations
from decode import SIGNS, KEY
# shape numbers of second_copy.txt, groups 1 and 2, in order
COPY = '1 2 1 3 4 5 6 1 7 8  9 10 11 1 5 12 1 7 13 14 5 4 1  15 16 1 17 18 7 19 17 20  11 1 4 1'.split()
READ = [KEY[t] for g in SIGNS.values() for t in g]
assert len(COPY) == len(READ) == 36
PAIRS = list(combinations(range(36), 2))
same = lambda x: {p for p in PAIRS if x[p[0]] == x[p[1]]}
c, r = same(COPY), same(READ)
print('signs', len(COPY), 'and', len(READ))
print('like pairs: copy', len(c), 'reading', len(r), 'in common', len(c & r))
def split(a, b):
    d = defaultdict(set)
    for x, y in zip(a, b): d[x].add(y)
    return {k: len(v) for k, v in d.items() if len(v) > 1}
print('letters with several shapes in the copy:', split(READ, COPY))
print('shapes of the copy with several letters:', {k: sorted({y for x, y in zip(COPY, READ) if x == k}) for k in split(COPY, READ)})
random.seed(1577); L = READ[:]; best = 0
for _ in range(20000):
    random.shuffle(L); best = max(best, sum(L[i] == L[j] for i, j in c))
print('best of 20000 shuffles of the same letters:', best)
