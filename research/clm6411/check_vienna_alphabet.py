"""Do the three rows of Clm 6411 read as Latin with the values of the Vienna 2223 / Karlsruhe 340 alphabet?

Each sign that has a like shape in targets/karlsruhe340/key.tsv may take only the values found there; the others are free.
For each row and each direction, count the whole-word stretches of a Latin corpus that fit, then the triples (one stretch
per row) that also give every shared sign one value. Control: the same test with the letters of the value sets shuffled.
Run from the repository root:  python research/clm6411/check_vienna_alphabet.py
"""
import random, sys
sys.path.insert(0, '.'); sys.stdout.reconfigure(encoding='utf-8')
from lang import lm, corpora
AL = 'abcdefghilmnopqrstux'
ROWS = ['X A B C D E F G H J'.split(), 'E G F K L K M N'.split(), 'Q R O P Y G Y G'.split()]
SHAPES = {'A': 'd', 'G': 'lx', 'Q': 'lx', 'E': 'nstucd', 'F': 'ori', 'M': 'ori', 'C': 'stucd', 'O': 'ru'}
words = [w for w in lm.norm(corpora.text(['la-gutenberg']), 'latin').split() if w.isalpha()]
held, words = words[-150000:], words[:-150000]          # the last part is kept back to measure the power
def stretches(n):
    s = set()
    for i in range(len(words)):
        t = ''; j = i
        while len(t) < n and j < len(words): t += words[j]; j += 1
        if len(t) == n: s.add(t)
    return s
ST = {n: stretches(n) for n in {len(r) for r in ROWS}}
def fits(row, sets):
    pos = {}
    for i, s in enumerate(row): pos.setdefault(s, []).append(i)
    rep = [p for p in pos.values() if len(p) > 1]
    con = [(i, set(sets[s])) for i, s in enumerate(row) if s in sets]
    return [t for t in ST[len(row)] if all(t[i] in v for i, v in con) and all(len({t[k] for k in p}) == 1 for p in rep)]
def test(sets):
    count, triples, sample = [], 0, []
    per = []
    for r in ROWS:
        f = [(t, r) for t in fits(r, sets)] + [(t, r[::-1]) for t in fits(r[::-1], sets)]
        count.append(len(f)); per.append([(t, dict(zip(q, t)), q is not r) for t, q in f])
    k13 = {}
    for t, d, b in per[2]: k13.setdefault(d['G'], []).append((t, b))
    idx = {}
    for t, d, b in per[1]: idx.setdefault((d['E'], d['F'], d['G']), []).append((t, b))
    for t, d, b in per[0]:
        for u in idx.get((d['E'], d['F'], d['G']), []):
            for v in k13.get(d['G'], []):
                triples += 1
                if len(sample) < 3: sample.append((t, u[0], v[0]))
    return count, triples, sample
print({n: len(s) for n, s in ST.items()}, 'different stretches per length')
print('alphabet as found   ', *test(SHAPES))
one = dict(SHAPES, X='d'); print('both triangles = d  ', *test(one))
strict = dict(SHAPES, G='l', Q='l'); print('chevron = l only    ', *test(strict))
rnd = random.Random(6411); out = []
for _ in range(20):
    p = dict(zip(AL, rnd.sample(AL, len(AL)))); out.append(test({s: ''.join(p[c] for c in v) for s, v in SHAPES.items()})[:2])
print('control, 20 shuffles: rows', [sorted(o[0][k] for o in out) for k in range(3)], 'triples', sorted(o[1] for o in out))
# Power: how often would a true Latin row be in the corpus at all? Whole-word stretches from text not used above.
for n in sorted(ST):
    got = []
    while len(got) < 3000:
        i = rnd.randrange(len(held) - 12); t = ''
        while len(t) < n: t += held[i]; i += 1
        if len(t) == n: got.append(t in ST[n])
    print(f'power, {n} letters: {sum(got) / len(got):.0%} of held-out stretches are in the list')
# Row 3 without the word-boundary condition: any 8 letters of running text, l or x for the chevrons, r or u for the fork.
import re
run = ''.join(words)
for name, a, b in (('forward', '(?=([lx].[ru]..([lx]).\\2))', None), ('backward', '(?=(([lx]).\\2..[ru].[lx]))', None)):
    hit = [m.group(1) for m in re.finditer(a, run)]
    # Y stands on both sides of the last chevron pair
    hit = [h for h in hit if (h[4] == h[6] if name == 'forward' else h[1] == h[3])]
    print(f'row 3 {name}, running text of {len(run):,} letters: {len(hit)} places', sorted(set(hit))[:12])
