#!/usr/bin/env python3
"""Second blind copy of the name list of sheet 149 against the glosses of 1645. Rule: RULE-NAMES.md.
Usage: python3 -I -B compare_names.py ../sheet149_blind.tsv names_blind_2.tsv     (or: draw)"""
import random, re, sys
SIX = [83, 84, 123, 124, 129, 158]
GLOSSED = {6: r'den+e?mar', 120: r'[wvu]+r?an.*g', 125: r'k(ö|oe|o)nigsmar', 126: r'fran', 127: r'sta+t+is', 128: r's.*[wv]e+d',
           138: r'gl(ü|ue|u)c?kst', 159: r'den+e?mar', 164: r's.*[wv]e+d', 168: r'hol+an', 169: r'lie?f+l', 173: r'f(ü|ue|u|i)h?n', 178: r'fr(ie|i)de?n?s.*tra[ck]?t'}
OTHERS = [n for n in [1, 2, 3, 4, 5, 7, *range(81, 180)] if n not in SIX and n not in GLOSSED]
drawn = random.Random(149).sample(OTHERS, 20)
mixed = sorted(SIX + list(GLOSSED) + drawn)
if sys.argv[1:] == ['draw']:
    print(*mixed); sys.exit()
def names(p):
    d = {}
    for l in list(open(p, encoding='utf-8'))[1:]:
        f = (l.rstrip('\n').split('\t') + [''] * 6)[:6]
        if f[0] == 'name' and f[3].strip().isdigit():
            d.setdefault(int(f[3]), []).append((f[2].strip(), f[4].strip()))
    return d
one, two = names(sys.argv[1]), names(sys.argv[2])
fits = lambda n, k: any(re.search(GLOSSED[k], re.sub(r'[\[\]?]', '', a).lower()) for a, _ in two.get(n, []))
print('numbers asked', len(mixed), 'copied', sum(n in two for n in mixed))
hit = 0
for n in GLOSSED:
    ok = fits(n, n); hit += ok
    print(f'  {n}: {two.get(n)} {"fits the gloss" if ok else "DOES NOT FIT"}')
print(f'glossed codes: {hit} of {len(GLOSSED)}')
rng = random.Random(1645); res = []
have = [n for n in mixed if n in two]
for _ in range(5000):
    m = dict(zip(have, rng.sample(have, len(have))))
    res.append(sum(k in m and fits(m[k], k) for k in GLOSSED))
print(f'5000 shuffles of the {len(have)} copied names: mean {sum(res)/5000:.2f}, best {max(res)}')
print('PASS' if hit >= 12 else 'FAIL')
print('six codes, copy 1 | copy 2:')
for n in SIX: print(f'  {n}: {one.get(n)} | {two.get(n)}')
print('twenty drawn, copy 1 | copy 2:')
for n in sorted(drawn): print(f'  {n}: {one.get(n)} | {two.get(n)}')
