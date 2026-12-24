"""T-S K24.24: do the rows of Alan Elbaum's reading (PGP 33913, 2026) add up to the sums he reads in the margin? Stdlib only."""
from fractions import Fraction as F
ROWS = """905 7/8 = 50 3/8, 130 3/8, 256 1/4, 91 1/2, 265, 112 3/8
528 = 105 1/2, 62 1/8, 38 3/8, 67 5/8, 53, 83 1/4, 118 1/8
1091 7/8 = 150 1/4, 17 1/2, 71, 126 3/8, 90 3/4, 397, 239
901 5/8 = 32, 41 3/4, 52 1/2, 128 1/8, 156 3/8, 390 7/8, 100
2050 1/2 = 198 1/8, 160 1/2, 329 3/4, 395 1/4, 250 1/2, 716 3/8
2071 1/8 = 511 7/8, 187 5/8, 185 7/8, 285 1/8, 900 5/8
2533 5/8 = 447 7/8, 359 1/2, 479 1/2, 568 1/2, 678 1/4
2536 5/8 = 480 3/8, 536 1/4, 331 5/8, 385 1/4, 803 1/8
1922 3/8 = 749 1/2, 365 1/2, 248 1/4, 385 3/8, 173 3/4
1163 = 254 3/8, 301 1/8, 220 3/4, 239 3/4, 147"""
v = lambda s: sum(F(x) for x in s.split())
ok = 0
for r in ROWS.splitlines():
    a, b = r.split(' = ')
    s = sum(v(x) for x in b.split(', '))
    ok += s == v(a)
    print(f'{a:9} row {float(s):9} {"agrees" if s == v(a) else "DIFFERS"}')
print(ok, 'of 10 rows agree')
