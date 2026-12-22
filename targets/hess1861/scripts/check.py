#!/usr/bin/env python3
"""Every count in NOTES.md for Hess's cipher: python3 scripts/check.py (about 10 s, fixed seeds)."""
import collections
import math
import random
import re
from fractions import Fraction as F

from decode import KEY, T, rows, words

W = words()
MUSIC = rows('music_hess1861.tsv')


def pairs(w, s):
    """Note-letter pairs. The first 'the ... rest' is written 'rest': r e s t against t h e, taken as r-t, e-h, t-e."""
    return list(zip(s if len(s) == len(w) else [s[0], s[1], s[3]], w))


P = [p for w, s in W for p in pairs(w, s)]
print('letters in his solution', len(P), '; letter notes', sum(len(s) for _, s in W), '; cells used', len({a for a, _ in P}))
print('letters the key gives right:', sum(KEY[a] == b for a, b in P), 'of', len(P))
print('words exact:', sum(''.join(KEY[x] for x in s) == w for w, s in W), 'of', len(W))
print('right occurrences:', dict(collections.Counter(b for a, b in P if KEY[a] == b)))


def best(ps):
    c = collections.defaultdict(collections.Counter)
    for a, b in ps:
        c[a][b] += 1
    return sum(x.most_common(1)[0][1] for x in c.values())


print('\n1. ROOM: the best any key could do:', best(P))
r = random.Random(3)
A, B = [a for a, _ in P], [b for _, b in P]
z = []
for _ in range(20000):
    r.shuffle(B)
    z.append(best(zip(A, B)))
print('   best possible key on the same text with its letters shuffled, 20,000 times: mean %.1f, most %d' % (sum(z) / len(z), max(z)))
ok = n = 0
for w, s in W:
    if len(s) != len(w):
        continue
    c = collections.defaultdict(collections.Counter)
    for w2, s2 in W:
        if w2 != w and len(s2) == len(w2):
            for a, b in zip(s2, w2):
                c[a][b] += 1
    for a, b in zip(s, w):
        n += 1
        ok += a in c and c[a].most_common(1)[0][0] == b
print('   each word read with a key made from the other words only:', ok, 'of', n, 'letters right')

print('\n2. ORDER of the table')
G, L = ['bcdf', 'ghjk', 'lmnp', 'qrst', 'vwxy'], 'qsth'
seen = {r_['letter']: r_['sign'] for r_ in rows('key.tsv') if r_['status'] == 'recovered' and r_['letter'] not in 'aeiou'}
col = {x: i for i, g in enumerate(G) for x in g}
print('   consonants on the pitch the order gives:', sum('cdefg'.index(k[0]) == col[v] for v, k in seen.items()), 'of', len(seen))
print('   and at the length it gives:', sum('cdefg'.index(k[0]) == col[v] and L[G[col[v]].index(v)] == k[1] for v, k in seen.items()),
      'of', len(seen), '; not:', [v for v, k in seen.items() if L[G[col[v]].index(v)] != k[1]])
ways = 1
for g in G:
    m = sum(x in seen for x in g)
    ways *= math.perm(4, m)
print('   chance that %d consonants all fall on the right pitch: %.1e' % (len(seen), ways / math.perm(20, len(seen))))

print('\n3. BARS: do the notes fill common time? (small notes left out; bars 12, 18, 19, 20 have a doubtful mark read so as to fill)')
V = dict(h=F(1, 2), q=F(1, 4), e=F(1, 8), s=F(1, 16), t=F(1, 32))


def value(tok):
    m = re.fullmatch(r'[A-Gr]\d?:([hqest])(\.*)', tok)
    return V[m.group(1)] * (2 - F(1, 2 ** len(m.group(2))))


off = []
for b in MUSIC:
    t = sum(value(k) for k in b['notes'].split() if k[0] != '(')
    if t != 1:
        off.append((b['bar'], b['word'], str(t - 1)))
print('   bars that add up exactly:', len(MUSIC) - len(off), 'of', len(MUSIC), '; not:', off)

print('\n4. TELEGRAPH form against the music')
raw = [l.rstrip('\n').split('\t') for l in open(T / 'telegraph_hess1861.txt', encoding='utf-8') if l[0] in 'PW']
page = re.sub(r'[^a-z]', '', ''.join(x[1] for x in raw if x[0][0] == 'P').lower())
div = [x for x in raw if x[0][0] == 'W']
assert page == ''.join(x[2] for x in div) and [x[1] for x in div] == [w for w, _ in W]
want = [''.join(s) + s[-1][1] for _, s in W]


def subseq(a, b):
    it = iter(b)
    return all(x in it for x in a)


print('   letters on the page', len(page), '; letters the music predicts', sum(map(len, want)))
print('   every word is the predicted one with letters left out, none wrong:', all(subseq(x[2], w) for x, w in zip(div, want)))
print('   words written in full:', sum(x[2] == w for x, w in zip(div, want)), 'of', len(W))
print('   words with letters missing:', [(x[1], x[2], w) for x, w in zip(div, want) if x[2] != w])
print('   doubled last letter present:', sum(x[2].endswith(w[-2:]) for x, w in zip(div, want)), 'of', len(W))
