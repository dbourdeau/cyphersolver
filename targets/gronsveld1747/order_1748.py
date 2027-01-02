#!/usr/bin/env python3
"""Do the new word values of 1748 (new_values_1748.tsv, ^2 to ^733) stand at their place in the alphabet of the 1747 list (key.tsv)?
Each new value is compared with every word of the 1747 list; the share of pairs in the right order is set against 1000 shuffles of the new values among their numbers."""
import csv, pathlib, random, re
H = pathlib.Path(__file__).resolve().parent
def n(s):
    s = re.sub('[^a-z]', '', s.lower()).replace('ae', 'aa').replace('ij', 'i')
    return s.translate(str.maketrans('yvjz', 'iuis'))
def read(f): return {r['code']: r['value'] for r in csv.DictReader(open(H / f, encoding='utf-8'), delimiter='\t') if re.fullmatch(r'\^\d+', r['code']) and int(r['code'][1:]) <= 733}
old = [(int(c[1:]), n(v)) for c, v in read('key.tsv').items()]
N = read('new_values_1748.tsv'); c = [int(x[1:]) for x in N]; v = [n(x) for x in N.values()]
def share(v): 
    p = [(a < b) == (x < y) for a, x in zip(c, v) for b, y in old if x != y]
    return sum(p) / len(p), len(p)
s, m = share(v); rng = random.Random(1748); z = []
for _ in range(1000): w = v[:]; rng.shuffle(w); z.append(share(w)[0])
print(f'{len(c)} new words of the list against {len(old)} of 1747: {s:.1%} of {m} pairs in order; 1000 shuffles: mean {sum(z)/1000:.1%}, most {max(z):.1%}')
for a, x in sorted(zip(c, N.values())):
    bad = [b for b, y in old if y != n(x) and (a < b) != (n(x) < y)]
    if len(bad) > 15: print(f'  out of place: ^{a} {x} ({len(bad)} pairs)')
