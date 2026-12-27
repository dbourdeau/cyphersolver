"""Test of the key: build the number values from the letter of 14 April and its slip alone, then read the words of the letter of 16 April with them.

Only words whose note has as many letters as the word has figures are used to build (u = v). A figure takes the letter that stands above it most often.
A word passes when every figure has a value and the result is the note; words that differ from the note only in spelling are listed. Signs as in copy 1.

  python targets/ernst1539/holdout.py
"""
import collections, re
import decode as d

n = lambda s: re.sub('[^a-z]', '', s.lower().replace('v', 'u').replace('y', 'i').replace('ß', 's'))
rows = [(r['place'], r['copy 1'].split(), n(r['period gloss'])) for r in d.table('copies.tsv') if r['copy 1'].split()[0].isdigit()]
first = [r for r in rows if r[0][:2] in ('13', '14', '15', '16')]
second = [r for r in rows if r[0][:2] in ('18', '19', '20')]
v = collections.defaultdict(collections.Counter)
used = [r for r in first if len(r[1]) == len(r[2])]
for _, s, g in used:
    for a, b in zip(s, g):
        v[a][b] += 1
key = {a: c.most_common(1)[0][0] for a, c in v.items()}
same = [a for a in key if key[a] == d.K[a]]
print('built from %d of the %d number words of 14 April: %d figures, %d as in key.tsv' % (len(used), len(first), len(key), len(same)))
exact, other = 0, []
for p, s, g in second:
    t = ''.join(key.get(x, '?') for x in s)
    if t == g:
        exact += 1
    else:
        other.append('%s for %s' % (t, g))
print('letter of 16 April: %d number words, %d exactly as the note, %d not: %s' % (len(second), exact, len(other), ', '.join(other)))
