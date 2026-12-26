"""Control for the null-digit rule (26 Dec 2026): "the digits 1 and 2 mean nothing, and a 0 left alone means nothing".
For every pair of digits, strip the pair from each sign and group the signs by what is left. A pair explains the key if signs
that fall together carry the same letter. The letters come from Harumi-Matsuba's key (matsuba/data/key.tsv), which was
built sign by sign without this rule; "·" (skipped) counts as the value "null".
usage (from targets/barlow1807): python scripts/null_digit_test.py"""
import itertools, collections
key = {}
for l in open('matsuba/data/key.tsv', encoding='utf8').read().splitlines()[1:]:
    c = l.split('\t')
    if len(c[0]) <= 3: key[c[0]] = (c[1], int(c[2]))
rows = []
for a, b in itertools.combinations('0123456789', 2):
    g = collections.defaultdict(list)
    for s, (v, n) in key.items():
        core = ''.join(ch for ch in s if ch not in (a, b))
        g['' if set(core) <= {'0'} else core].append((s, v, n))
    pairs = ok = 0
    for m in g.values():
        for x, y in itertools.combinations(m, 2):
            pairs += 1; ok += x[1] == y[1]
    rows.append((ok / pairs if pairs else 0, ok, pairs, a + b, g))
rows.sort(key=lambda r: -r[0])
print('pair  sign pairs that fall together  same letter  share')
for r in rows[:6]: print(f'{r[3]:5s} {r[2]:5d} {r[1]:5d}  {r[0]:.2f}')
g = next(r for r in rows if r[3] == '12')[4]
print('groups of the pair 12:')
for core, m in sorted(g.items(), key=lambda x: (len(x[0]), x[0])):
    if len(m) > 1: print(f'  {core or "(nothing)":10s}', ' '.join(f'{s}={v}({n})' for s, v, n in sorted(m, key=lambda x: -x[2])))
