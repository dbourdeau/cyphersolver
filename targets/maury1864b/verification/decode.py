"""Decode Brent LSM 8932.1.95 and .96 under the frozen protocol (PROTOCOL.md).
Run from this folder: python3 decode.py > decode_v1.txt"""
import json, random, hashlib
from pathlib import Path
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
here = Path(__file__).resolve().parent
S = json.loads((here / 'settled.json').read_text())
for line in (here / 'freeze/settled.sha256').read_text().splitlines():
    h, f = line.split(None, 1)
    assert hashlib.sha256((here / f.strip()).read_bytes()).hexdigest() == h, f
KEYS = ['COMPLETEVICTORY', 'MANCHESTERBLUFF', 'COMERETRIBUTION']

def dec(groups, key, start=0):
    out, k = [], start
    for g in groups:
        s = ''
        for c in g:
            s += '?' if c not in A else A[(A.index(c) - A.index(key[k % len(key)])) % 26]
            k += 1
        out.append(s)
    return out

# word list for item 95
words = set()
for w in Path('/usr/share/dict/words').read_text().split():
    if 3 <= len(w) <= 10 and w.isalpha() and w.islower():
        words.add(w.upper())
words |= set('ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE TWENTY THIRTY FORTY FIFTY SIXTY SEVENTY EIGHTY NINETY HUNDRED THOUSAND AND'.split())

def coverage(s):
    n = len(s); best = [0] * (n + 1)
    for i in range(1, n + 1):
        best[i] = best[i - 1]
        for j in range(max(0, i - 10), i - 2):
            if s[j:i] in words:
                best[i] = max(best[i], best[j] + (i - j))
    return best[n] / n if n else 0

rng = random.Random(20261209)
print('== Item 95 ==')
g95 = S['95']['groups']
for key in KEYS:
    d = dec(g95, key); s = ''.join(d)
    print(key, '/'.join(d), 'coverage %.3f' % coverage(s.replace('?', '')))
key = KEYS[0]; real = coverage(''.join(dec(g95, key)).replace('?', ''))
letters = [c for c in ''.join(g95) if c != '?']
nk = [coverage(''.join(dec(g95, ''.join(rng.sample(key, 15)))).replace('?', '')) for _ in range(1000)]
nc = []
for _ in range(1000):
    p = letters[:]; rng.shuffle(p)
    nc.append(coverage(''.join(dec([''.join(p)], key))))
print('95 real %.3f; key-permutation null max %.3f; cipher-shuffle null max %.3f' % (real, max(nk), max(nc)))

print('\n== Item 96 ==')
g96 = S['96']['groups']
align = S['alignment_96']

def score(groups, key, start=0):
    d = dec(groups, key, start); hit = tot = 0; rows = []
    for idx, word in align:
        ids = [int(x) for x in idx.split(',')]
        got = ''.join(d[i] for i in ids); ct = ''.join(groups[i] for i in ids)
        if word is None:
            rows.append((ct, got, '-', '')); continue
        m = sum(a == b for a, b in zip(got, word)); hit += m; tot += len(word)
        rows.append((ct, got, word, '%d/%d' % (m, len(word))))
    return hit, tot, rows

for key in KEYS:
    h, t, rows = score(g96, key)
    print(key, 'strict rule: %d/%d = %.3f' % (h, t, h / t))
h, t, rows = score(g96, KEYS[0])
for r in rows: print('  ', *r, sep='\t')
real = h
nk = [score(g96, ''.join(rng.sample(KEYS[0], 15)))[0] for _ in range(1000)]
flat = ''.join(g96); lens = [len(g) for g in g96]
nc = []
for _ in range(1000):
    p = list(flat); rng.shuffle(p); it = iter(p)
    nc.append(score([''.join(next(it) for _ in range(L)) for L in lens], KEYS[0])[0])
print('96 strict real %d/%d; key-permutation null max %d; cipher-shuffle null max %d' % (real, t, max(nk), max(nc)))
