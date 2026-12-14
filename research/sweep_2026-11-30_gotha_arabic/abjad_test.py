"""Test of the 'abjad numeral' idea on A 1299 fols. 106r/106v (reads A1299_tokens_v2.txt).

Hypothesis: the rows are Eastern Arabic numerals (9 = ٩, V = ٧, ^ = ٨, 4 = ٤, 3 = ٣, 2 = ٢, 6 = ٦, phi = ٥,
each tally stroke = ١) that encode letters through abjad values. Letters (ta, sh, ha, ayn, ra, fa) and every glyph not
in the digit table act as breaks. The glyph-to-digit mapping is a guess made from shapes; it is the thing under test.

Tests
 A. digit-per-letter: map digit d to the abjad letter of value d (1 alif ... 9 ta) and compare the digit frequencies with
    the share those nine letters have in Arabic text.
 B. positional numbers: read each digit run as a decimal number; abjad values above 9 need a 0 digit, none exists.
 C. additive: value of a run = sum of its digits (a tally system); hit = the sum is one of the 28 abjad values.
    Null: shuffle the digit tokens among the digit slots of the same line, 10000 times; same break structure.
Run: python -I abjad_test.py
"""
import random
from collections import Counter

DIG = {'9': 9, 'V': 7, '^': 8, '4': 4, '3': 3, '2': 2, '6': 6, 'phi': 5}
ABJAD = set(list(range(1, 10)) + list(range(10, 100, 10)) + list(range(100, 1000, 100)) + [1000])
# rough share of each letter in running Arabic text (percent): alif 12.5, ba 4.5, jim 1.8, dal 2.9, ha 2.4(h), waw 6.6, zay 0.9, h. 2.0, ta 1.2
AR = {1: 12.5, 2: 4.5, 3: 1.8, 4: 2.9, 5: 2.4, 6: 6.6, 7: 0.9, 8: 2.0, 9: 1.2}

rows = {}
for l in open('A1299_tokens_v2.txt', encoding='utf8'):
    if l.startswith('#') or not l.strip():
        continue
    k, t = l.rstrip('\n').split('\t')
    rows[k] = t.split()


def to_slots(ts):
    """list of ('d', value) for digits (strokes are 1s) and ('b', None) for breaks."""
    out = []
    for t in ts:
        if set(t) == {'|'}:
            out += [('d', 1)] * len(t)
        elif t in DIG:
            out.append(('d', DIG[t]))
        else:
            out.append(('b', None))
    return out


def runs_of(slots):
    runs, cur = [], []
    for kind, v in slots:
        if kind == 'd':
            cur.append(v)
        else:
            if cur:
                runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return runs


slots = {k: to_slots(v) for k, v in rows.items()}
allruns = [r for s in slots.values() for r in runs_of(s)]
digits = [d for r in allruns for d in r]
print('digit tokens', len(digits), ' runs', len(allruns), ' run lengths', dict(sorted(Counter(len(r) for r in allruns).items())))
print('digit frequency', dict(sorted(Counter(digits).items())))

# A
tot = Counter(digits)
n = len(digits)
print('\nTEST A: digit-per-letter')
share9 = sum(AR.values())
print(f'  the nine letters alif..ta make about {share9:.0f}% of Arabic text; here they would be 100% of the stream.')
for d in range(1, 10):
    print(f'  digit {d}: {100*tot[d]/n:5.1f}% of digits   vs   {100*AR[d]/share9:5.1f}% of those nine letters in Arabic')
chi = sum((tot[d] - n * AR[d] / share9) ** 2 / (n * AR[d] / share9) for d in range(1, 10))
print(f'  chi-square vs Arabic proportions: {chi:.0f} on 8 df (5% critical value 15.5)')

# B
print('\nTEST B: positional decimal numbers')
print('  zero digits in the data:', tot[0], '-> no run can equal 10, 20 ... 100 ... (abjad tens/hundreds end in 0).')
print('  runs of length >= 2:', sum(1 for r in allruns if len(r) >= 2), 'of', len(allruns), '; none can be an abjad value >= 10.')

# C
def hits(slotdict):
    h = tot_runs = 0
    for s in slotdict.values():
        for r in runs_of(s):
            tot_runs += 1
            if sum(r) in ABJAD:
                h += 1
    return h, tot_runs


obs, nr = hits(slots)
sums = Counter(sum(r) for r in allruns)
print('\nTEST C: additive sums as abjad values')
print('  run sums (value: count):', dict(sorted(sums.items())))
random.seed(1)
null = []
for _ in range(10000):
    sh = {}
    for k, s in slots.items():
        vals = [v for kind, v in s if kind == 'd']
        random.shuffle(vals)
        it = iter(vals)
        sh[k] = [('d', next(it)) if kind == 'd' else (kind, v) for kind, v in s]
    null.append(hits(sh)[0])
mean = sum(null) / len(null)
sd = (sum((x - mean) ** 2 for x in null) / len(null)) ** 0.5
p = sum(1 for x in null if x >= obs) / len(null)
print(f'  runs {nr}; sums that are abjad values: {obs}; null mean {mean:.1f} sd {sd:.1f}; P(null >= observed) = {p:.3f}')
big = sorted(s for s in sums if s > 10)
print('  sums above 10 and whether abjad:', [(s, s in ABJAD) for s in big])
print('  sums that are NOT abjad values:', sorted(s for s in sums if s not in ABJAD))
