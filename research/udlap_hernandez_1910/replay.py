"""Recount every figure of README.md from pairs.tsv and key.tsv. No network. Exit 0 if nothing differs.

usage: python3 -I -B replay.py
"""
import csv
import os
import random
import sys
import unicodedata
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
bad = []


def table(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def check(what, got, want):
    print(('ok   ' if got == want else 'DIFF ') + f'{what}: {got}' + ('' if got == want else f' (README: {want})'))
    if got != want:
        bad.append(what)


def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if 'a' <= c <= 'z')


def align(tok, clear, key):
    """Global alignment, free ends on the clear side only (same rules as the program hashed before the test)."""
    n, m = len(tok), len(clear)
    S = [[0] * (m + 1) for _ in range(n + 1)]
    T = [[None] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        S[i][0], T[i][0] = -i, 'U'
        kind, v = tok[i - 1]
        for j in range(1, m + 1):
            if kind == 'c':
                s = 1 if v == clear[j - 1] else -1
            else:
                s = 1 if key.get(v) == clear[j - 1] else 0
            best, t = S[i - 1][j - 1] + s, 'D'
            if S[i - 1][j] - 1 > best:
                best, t = S[i - 1][j] - 1, 'U'
            left = S[i][j - 1] + (0 if i == n else -1)
            if left > best:
                best, t = left, 'L'
            S[i][j], T[i][j] = best, t
    out, i, j = [None] * n, n, m
    while i > 0:
        t = T[i][j]
        if t == 'D':
            out[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif t == 'U':
            i -= 1
        else:
            j -= 1
    return out


def score(tok, clear, key, skip):
    r = good = cases = 0
    for (kind, v), a in zip(tok, align(tok, clear, key)):
        if kind == 'n':
            r += 1
            if v in key and r not in skip:
                cases += 1
                good += a is not None and clear[a] == key[v]
    return good, cases


pairs, keyrows = table('pairs.tsv'), table('key.tsv')
key = {r['number']: r['letter'] for r in keyrows if r['letter']}
nums = defaultdict(list)
for r in pairs:
    if r['kind'] == 'number':
        nums[r['folio']].append(r)

# copies
for f, n in (('4038', 51), ('5145', 34), ('5150', 36)):
    check(f'{f} numbers', len(nums[f]), n)
    check(f'{f} numbers equal in both copies', sum(r['copy_A'] == r['copy_B'] == r['token'] for r in nums[f]), n)
check('4038 gloss letters equal in both copies', sum(r['gloss_A'] == r['gloss_B'] != '?' for r in nums['4038']), 45)
check('4038 gloss letters left open', sum(r['gloss'] == '?' for r in nums['4038']), 3)
rec = [r for r in nums['5145'] if r['recopy_C'] != '-']
check('5145 second blind copy', (sum(r['recopy_C'] == r['recopy_D'] == r['token'] for r in rec), len(rec)), (13, 13))

# the table follows from the gloss of 4038 alone
c = defaultdict(Counter)
for r in nums['4038']:
    if r['gloss'] != '?':
        c[r['token']][r['gloss']] += 1
check('numbers with two different gloss letters', sum(len(x) > 1 for x in c.values()), 0)
check('key.tsv equals the table from the gloss', {n: next(iter(x)) for n, x in c.items()} == key, True)
check('values, seen twice or more', (len(key), sum(sum(x.values()) > 1 for x in c.values())), (24, 15))
est = {n for n, x in c.items() if sum(x.values()) > 1}

# gloss of 4038 against the printed text
g = [r for r in nums['4038'] if r['table'] != '-']
check('4038 table against the printed text', (sum(r['table'] == r['clear'] for r in g), len(g)), (49, 50))
check('4038 disagreement', [(r['line'], r['rank'], r['token'], r['clear']) for r in g if r['table'] != r['clear']], [('5', '8', '89', 'l')])

# the two held-out telegrams
for f, skip, want, best, strict, strong in (('5145', range(15, 23), (13, 13), 0.6154, (8, 8), (11, 11)),
                                            ('5150', (), (16, 16), 0.4375, (12, 12), (7, 7))):
    tok, clear = [], ''
    for r in pairs:
        if r['folio'] != f:
            continue
        if r['kind'] == 'clear':
            w = norm(r['token'])
            tok += [('c', x) for x in w]
            clear += w
        else:
            tok.append(('n', r['token']))
            clear += r['clear']
    got = score(tok, clear, key, set(skip))
    check(f'{f} decisive cases', got, want)
    rng, ks, w = random.Random(3112), sorted(key), []
    for _ in range(200):
        ls = [key[k] for k in ks]
        rng.shuffle(ls)
        a, b = score(tok, clear, dict(zip(ks, ls)), set(skip))
        w.append(a / b)
    check(f'{f} best of 200 shuffled tables', round(max(w), 4), best)
    check(f'{f} criterion reached', got[1] >= 12 and got[0] / got[1] >= max(.85, max(w) + .30), True)
    dec = [r for r in nums[f] if r['decisive'] == 'yes']
    check(f'{f} column agree', (sum(r['agree'] == 'yes' for r in dec), len(dec)), want)
    d = defaultdict(list)
    for r in dec:
        d[r['token']].append(r['table'] == r['clear'])
    check(f'{f} distinct numbers', (sum(map(all, d.values())), len(d)), strict)
    s = [r for r in dec if r['token'] in est]
    check(f'{f} values seen twice only', (sum(r['table'] == r['clear'] for r in s), len(s)), strong)
known = [r for r in nums['5145'] if r['decisive'] == 'no']
check('5145 excluded places with a value', (sum(r['agree'] == 'yes' for r in known), len(known)), (6, 6))

# words written out in full by the frozen table
for f, want in (('5145', []), ('5150', ['son', 'de'])):
    w = defaultdict(list)
    for r in nums[f]:
        w[r['word']].append(r['table'] != '-')
    check(f'{f} words from the table alone', [k.split(':')[1] for k, v in w.items() if all(v)], want)
    check(f'{f} cipher words', len(w), {'5145': 6, '5150': 9}[f])

# exploratory: values taken from the known clear text, and the grid
new = defaultdict(Counter)
for f in nums:
    for r in nums[f]:
        if r['token'] not in key:
            new[r['token']][r['clear']] += 1
check('exploratory values', len(new), 19)
check('exploratory values with two letters', sum(len(x) > 1 for x in new.values()), 0)
check('seen twice or more', sum(sum(x.values()) > 1 for x in new.values()), 10)
cell = lambda n: ((int(n[0]) - 1) // 3, n[1])
grid, clash = {}, 0
for n, l in key.items():
    clash += grid.setdefault(cell(n), l) != l
check('grid cells filled by the frozen table, clashes', (len(grid), clash), (13, 0))
hit = {n: grid[cell(n)] == next(iter(x)) for n, x in new.items() if cell(n) in grid}
check('exploratory values foreseen by the grid', (sum(hit.values()), len(hit)), (11, 11))
allv = {**key, **{n: next(iter(x)) for n, x in new.items()}}
full = defaultdict(set)
for n, l in allv.items():
    full[cell(n)].add(l)
check('all values: numbers, cells, clashes', (len(allv), len(full), sum(len(x) > 1 for x in full.values())), (43, 20, 0))
rows = {}
for (b, u), l in full.items():
    rows.setdefault(b, ['.'] * 10)[int(u)] = next(iter(l))
check('grid', [''.join(rows[b]) for b in sorted(rows)], sys.argv[1:] or ['lc.mxfrh..', 'g.ieud...a', 'osvnq...yt'])

print('differences:', len(bad))
sys.exit(1 if bad else 0)
