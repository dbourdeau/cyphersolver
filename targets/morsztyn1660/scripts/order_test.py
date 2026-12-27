#!/usr/bin/env python3
"""Shuffle tests for the claim that R7517's plain numbers run in alphabetical order, one 26-letter alphabet
repeated every 26 numbers (22-47, 48-73, 74-99), and that its marked syllables also rise alphabetically.
Uses only the period glosses (transcription/glosses.tsv). Run from the folder: python3 scripts/order_test.py"""
import os, random, collections
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = 'a ą b c d e ę f g h i k l m n o p q r s t u w x y z'.split()
gl = collections.defaultdict(set)
for l in open(f'{H}/transcription/glosses.tsv', encoding='utf8'):
    if l.strip() and l[0] != '#':
        run, n, v = l.rstrip('\n').split('\t'); gl[n].add(v)
plain = {int(n): next(iter(v)) for n, v in gl.items() if n.isdigit()}
def score(d): return max(sum(1 for n, c in d.items() if A[(n - s) % 26] == c) for s in range(26))
rnd = random.Random(20261225); nums = list(plain); vals = [plain[n] for n in nums]; null = []
for _ in range(100000):
    rnd.shuffle(vals); null.append(score(dict(zip(nums, vals))))
real = score(plain)
print(f'1. Plain numbers: {len(plain)} distinct numbers carry a one-letter gloss; {real} of them fit the alphabet '
      f'{" ".join(A)} repeated every 26 from 22.')
print(f'   Control: the same {len(plain)} glossed letters shuffled over the same numbers, 100,000 times (seed 20261225): '
      f'best {max(null)}, mean {sum(null)/len(null):.2f}; shuffles reaching {real}: {sum(1 for x in null if x >= real)}.')
pairs = sorted((a, b, plain[a]) for a in plain for b in plain if a < b and (b - a) % 26 == 0 and plain[a] == plain[b])
bad = [(a, b) for a in plain for b in plain if a < b and (b - a) % 26 == 0 and plain[a] != plain[b]]
print('   Period 26 from the glosses alone (same letter glossed 26 or 52 apart): ' + ', '.join(f'{v} {a}/{b}' for a, b, v in pairs) + f'; disagreeing pairs: {len(bad)}.')
res = {(n - 22) % 26 for n in plain}
print('   Letters fixed by a gloss on some number of their residue: ' + ' '.join(A[r] for r in sorted(res)))
print('   Letters resting on order alone: ' + ' '.join(A[r] for r in range(26) if r not in res))
for mark, name in (('"', 'two dots'), ('-', 'bar')):
    syl = sorted((int(n[1:]), next(iter(v))) for n, v in gl.items() if n.startswith(mark))
    seq = [v for _, v in syl]
    def lis(x):
        best = []
        for i in range(len(x)):
            best.append(1 + max([best[j] for j in range(i) if x[j] <= x[i]] or [0]))
        return max(best)
    real = lis(seq); null = []
    for _ in range(100000):
        s = seq[:]; rnd.shuffle(s); null.append(lis(s))
    print(f'2. Syllables with {name}: {len(syl)} glossed ({", ".join(f"{v} {n}" for n, v in syl)}); longest run in alphabetical '
          f'order {real} of {len(syl)}. Control, 100,000 shuffles: best {max(null)}, shuffles reaching {real}: {sum(1 for x in null if x >= real)}.')
