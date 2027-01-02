"""Do the six cipher passages and the clear draft fit five alphabets, and no other number? Standard library only.

Each cipher letter of words.tsv is set against its letter in the reading. A letter that comes back in the same alphabet
should keep its value; the table counts those that do not."""
import collections, random
import decode
P = collections.OrderedDict()
for w in decode.table('words.tsv'):
    r = P.setdefault(w['run'], ['', '']); r[0] += w['cipher'].replace(' ', ''); r[1] += decode.fold(w['reading'])
P = list(P.values())


def misfits(P, n):
    f = collections.defaultdict(collections.Counter)
    for a, b in P:
        for i, (x, y) in enumerate(zip(a, b)): f[i % n, x][y] += 1
    return sum(sum(c.values()) - max(c.values()) for c in f.values()), sum(sum(c.values()) - 1 for c in f.values())


assert all(len(a) == len(b) for a, b in P)
print('lengths of the passages', [len(a) for a, b in P])
for n in range(1, 10): print(n, 'alphabets: %d of %d repeated letters change their value' % misfits(P, n))
random.seed(1); low = []
for _ in range(1000):
    t = list(''.join(b for a, b in P)); random.shuffle(t); j = iter(t)
    low.append(misfits([(a, ''.join(next(j) for _ in b)) for a, b in P], 5)[0])
print('five alphabets, the clear text shuffled 1,000 times: at least', min(low), 'change')
