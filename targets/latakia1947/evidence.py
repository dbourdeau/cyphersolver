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


from replay import cut, groups, table

for rtl in (True, False):
    for shift in (0, 1):
        print('RTL' if rtl else 'LTR', shift,
              len({k for v in groups.values() for k in cut(v, rtl, shift)}), 'types')

trained = {r['pair']: r['plain'] for r in table if r['grade'] == 'C' or r['pair'] == '47'}
predicted = {r['pair']: r['plain'] for r in table if r['basis'] == 'order'}
first = trained | predicted
assert not set(predicted).intersection(rows['A'] + rows['B'])
assert predicted == {'18': 'ث', '24': 'خ', '27': 'ذ', '39': 'ظ'}
for label, seq in rows.items():
    print(label, len(seq), 'pairs, predictions', [(i, k, predicted[k])
          for i, k in enumerate(seq, 1) if k in predicted])
    print(''.join(first.get(k, '[' + k + ']') for k in seq))
    assert ''.join(k[::-1] for k in seq) == ''.join(s[:5][::-1] for s in groups[label])
end = rows['D'] + rows['E']
assert len(end) == 155 and end.count('46') == 6
print('D + E groups', len(groups['D']) + len(groups['E']))
for d in (trained, first, key):
    print(sum(k in d for k in end), '/', len(end), 'unassigned', Counter(k for k in end if k not in d))


def shuffle(blocks, d, seed):
    edges = Counter((a, b) for seq in blocks for a, b in zip(seq, seq[1:]) if a in d and b in d)
    classes = [[k for k in sorted(d) if len(d[k]) == n] for n in [1, 2]]

    def score(m):
        return sum(logp(m[a], m[b])*n for (a, b), n in edges.items()) / sum(edges.values())

    real = score(d)
    rng = random.Random(seed)
    ge = 0
    for _ in range(10000):
        shuffled = {}
        for ks in classes:
            vals = [d[k] for k in ks]
            rng.shuffle(vals)
            shuffled.update(zip(ks, vals))
        ge += score(shuffled) >= real
    print(len(d), 'values, edges', sum(edges.values()), 'score', round(real, 5), ge, '/ 10000')
    assert ge == 0


shuffle([rows['D'], rows['E']], first, 4508)


def clean(label):
    flags = [bool('?' in s) for s in groups[label] for _ in range(5)]
    return ['?' if a or b else k for k, a, b in zip(rows[label], flags[::2], flags[1::2])]


known = set(clean('A') + clean('B')) - {'?', '47'}
blocks = [[k if k in known else '?' for k in clean(b)] for b in 'DE']
used = set(sum(blocks, [])) - {'?'}
print('Clean repeated pairs', sum(k in used for k in sum(blocks, [])))
shuffle(blocks, {k: trained[k] for k in used}, 4528)
