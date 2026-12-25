"""The 196 pairs in 14 rows of 14: the five rare cells all stand in the last column (issue #2726)."""
from collections import Counter
from math import comb
from ct import DIGITS
P = [DIGITS[i:i + 2] for i in range(0, 392, 2)]
RARE = {'92', '93', '94', '71', '04'}
at = [i % 14 for i, p in enumerate(P) if p in RARE]
body = [p for i, p in enumerate(P) if i % 14 != 13]
c = Counter(body); n = len(body); k = len(c)
print('rare cells:', len(at), 'in columns (0-13)', sorted(set(at)))
print('chance that all fall in one given column: %.3e; in any one of 14: %.3e' % (comb(14, len(at)) / comb(196, len(at)), 14 * comb(14, len(at)) / comb(196, len(at))))
print('first 13 columns:', n, 'pairs,', k, 'cells, counts', min(c.values()), 'to', max(c.values()))
print('chi2 against flat, %d df: %.2f' % (k - 1, sum((x - n / k) ** 2 / (n / k) for x in c.values())))
print('IoC: %.5f' % (sum(x * (x - 1) for x in c.values()) / (n * (n - 1))))
