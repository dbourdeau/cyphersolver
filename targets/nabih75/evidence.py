"""Repeat the Arabic checks using the OpenITI al-Jahiz text in the project registry."""
from collections import Counter
import hashlib
import math
import random
import re
import sys

from replay import ROOT, key, rows

sys.path.insert(0, str(ROOT.parents[1]))
from lang import corpora

raw = corpora.text(['ar-jahiz']).replace('\r', '')
assert hashlib.sha256(raw.encode('utf-8')).hexdigest() == '6e8fe22dfa6eb535a4f73af8299872803a1c6344ecb371b7d44412e6e5f10892'
source = raw.split('#META#Header#End#')[1]
text = re.sub('[^ء-غف-ي]', '', source.translate(str.maketrans('أإآؤئى', 'اااويي')))
freq = Counter(a+b for a, b in zip(text, text[1:]))
marg = Counter(text[:-1])


def logp(a, b):
    return math.log((freq[a[-1]+b[0]] + .2) / (marg[a[-1]] + .2*32))


from replay import abjad, rule

modern = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
t = re.sub('[^'+modern+']', '', source.translate(str.maketrans('أآإؤئىة', 'اااوييه')))
counts = [Counter(t[i:i+n] for i in range(len(t)-n+1)) for n in range(1, 5)]
training = [rows[b] for b in 'ABCDEFGH']
symbols = sorted(set(sum(training, [])))


def score_runs(runs):
    return sum(w * math.log1p(counts[j][s[i:i+j+1]])
               for s in runs for j, w in enumerate([.1, .4, 1, 1])
               for i in range(len(s)-j))


def trial(order, direction, offset, separator):
    # The original trial wrapped 81 and forced 12 to be a letter.
    k = {x: order[(((int(x)-23)//2)*direction+offset) % len(order)]
         if x != '12' else separator for x in symbols}
    runs = [''.join(k[x] for x in run) for run in training]
    score = score_runs(runs)
    return score, direction, offset, separator, ' | '.join(runs)


for order in (modern, abjad):
    trials = sorted((trial(order, d, o, s) for d in (1, -1)
                     for o in range(len(order)) for s in order), reverse=True)
    print('Order', order, len(trials), 'trials. Score, direction, rotation, 12, output')
    for score, *details in trials[:3]:
        print(round(score, 2), *details)
    if order == abjad:
        assert trials[0][1:4] == (1, 0, 'ل')
        print('Best other direction or offset', max(x for x in trials if x[1:3] != (1, 0)))

# Retrospective comparison under the published boundary and unknown-sign rules.
for section in ('ABCDEFGH', 'I', 'ABCDEFGHI'):
    scores = []
    for name, order in [('modern', modern), ('abjad', abjad)]:
        for d in (-1, 1):
            for o in range(len(order)):
                k = {x: order[((int(x)-23)//2*d+o) % len(order)]
                     for x in symbols if x not in ('12', '81')}
                runs = [''.join(k.get(x, ' ') for x in rows[b]) for b in section]
                scores.append((score_runs(runs), name, d, o))
    results = sorted(scores, reverse=True)
    assert results[0][1:] == ('abjad', 1, 0)
    print(section, len(results), 'rules. Top two', results[:2])


for b, run in rows.items():
    print(b, ''.join(rule.get(x, '[…]') for x in run).replace('SEPARATOR', ' ').strip())
assert set(rows['I']) <= set(symbols)
print('Last row', len(rows['I']), 'pairs, dividers', rows['I'].count('12'))
print('All dividers', sum(rows.values(), []).count('12'))


def shuffle(within):
    seq = [k for k in rows['I'] if within or k != '12']
    letters = sorted(set(seq) - {'12'})
    edges = Counter((a, b) for a, b in zip(seq, seq[1:]) if '12' not in (a, b))
    vals = [key[k] for k in letters]

    def score(d):
        return sum(logp(d[a], d[b])*n for (a, b), n in edges.items()) / sum(edges.values())

    real = score(key)
    rng = random.Random(4507)
    ge = 0
    for _ in range(10000):
        rng.shuffle(vals)
        ge += score(dict(zip(letters, vals))) >= real
    print('within' if within else 'joined', len(letters), sum(edges.values()), ge, '/ 10000')
    assert ge == (513 if within else 547)


shuffle(False)
shuffle(True)
