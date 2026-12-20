"""Frozen test: does the alphabet of HCPortal key 23 (HStAM 4 d Nr. 1218 image 0091) give the letters the period decipherer
wrote over page 1 of the 1634 document (Nr. 1218 image 0003)? usage: python -I test_key.py inputs/key_alphabet_A.tsv inputs/pairs_P1.tsv inputs/pairs_P2.tsv N"""
import sys, csv, random
def norm(c): return {'j': 'i', 'v': 'u', 'y': 'y'}.get(c, c)
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or l.startswith('letter'): continue
    p, c = l.rstrip('\n').split('\t')
    for g in c.split(): key[g] = p
def load(f):
    rows = [r for r in csv.reader(open(f, encoding='utf-8'), delimiter='\t') if len(r) >= 4]
    if rows[0][0].lower().startswith('line'): rows = rows[1:]
    return rows
a, b = load(sys.argv[2]), load(sys.argv[3])
pairs = []
for x, y in zip(a, b):
    n1, n2 = x[2].strip().rstrip('?').replace('?', ''), y[2].strip().rstrip('?').replace('?', '')
    g1, g2 = x[3].strip().rstrip('?').lower(), y[3].strip().rstrip('?').lower()
    if n1 == n2 and g1 == g2 and len(n1) == 2 and len(g1) == 1: pairs.append((n1, norm(g1)))
def score(k): return sum(1 for n, g in pairs if n in k and norm(k[n]) == g) / len(pairs)
real = score(key)
groups, letters = list(key), [key[g] for g in key]
nulls = []
for s in range(int(sys.argv[4])):
    v = letters[:]; random.Random(s).shuffle(v); nulls.append(score(dict(zip(groups, v))))
print(f'agreed pairs: {len(pairs)} (of {len(a)} groups); distinct groups: {len(set(n for n, g in pairs))}')
print(f'agreement with key 23: {real:.3f}; shuffled keys max {max(nulls):.3f} mean {sum(nulls)/len(nulls):.3f}; PASS={real >= 0.90 and real > max(nulls)}')
print('disagreements:', [(n, g, key.get(n)) for n, g in pairs if norm(key.get(n, '?')) != g])
