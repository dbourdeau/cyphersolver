"""Draw fixed before any image was opened: 20 of the 50 telegrams the survey put under the Portuguese vocabulary.  python3 -I -B sample.py"""
import random
L = {'C11081493300': '38 41 43 45', 'C11081493400': '6 8 10 12 14 16 18 20 22 24 26 28 30', 'C11081493700': '30 32 34 36 38 39 40 42 43',
     'C11081493900': '22 26 27-28 65', 'C11081494000': '22 24 26 36-37 40 44', 'C11081494600': '34 36 38 40 42 43 49 51',
     'C11081494700': '8 12 15 17', 'C11081494800': '4 13'}
A = [(c, p) for c, s in L.items() for p in s.split()]
assert len(A) == 50
S = set(random.Random('kasuga-test2 destroyers 23 December 2026').sample(A, 20))
for a in A:
    if a in S: print(*a, sep='\tp.')
