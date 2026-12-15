"""Escalation, known key: Kvant's 1648 Cantersten table (targets/cantersten1648/contributor_kvant/nyckel_1648.tsv,
em_bokstav) put in place of the 1657 blind key wherever the two differ, applied to the same runs; prints every word of
reading.txt whose letters change, with its old status."""
import csv, os, re
from decode import runs, key
here = os.path.dirname(os.path.abspath(__file__))
k48 = {str(int(r['kod'])): r['em_bokstav'] for r in csv.DictReader(open(os.path.join(here, '../../cantersten1648/contributor_kvant/nyckel_1648.tsv'), encoding='utf-8'), delimiter='\t')}
fold = lambda c: {'w': 'v', 'u': 'v', 'j': 'i'}.get(c, c)
diff = sorted((int(c), key.get(c), v) for c, v in k48.items() if v and fold(v) != fold(key.get(c, '?')))
print('codes where the 1648 table differs from the 1657 blind key (code, 1657, 1648):', diff)
def d1(t, k):
    d = re.sub(r'[^0-9]', '', t)
    if not d: return ['_']
    return [k.get(str(int(d)), '[%s]' % d)]
rd = [l.rstrip('\n').split('|') for l in open(os.path.join(here, '../reading.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
k2 = dict(key); k2.update({c: v for c, v in k48.items() if v})
changed = 0
for r, (p, row, w) in zip(runs, rd):
    a = [d1(t, key)[0] for t in r['tok']]; b = [d1(t, k2)[0] for t in r['tok']]
    # walk words through the token letters
    i = 0; pos = 0; starts = []
    s_old = ''.join(a)
    # map letter offsets to tokens
    off = []
    for ti, x in enumerate(a):
        off += [ti] * len(x)
    for word in w.split():
        L = len(word.lstrip('*='))
        toks = sorted(set(off[pos:pos + L])); pos += L
        old = ''.join(a[t] for t in toks); new = ''.join(b[t] for t in toks)
        if old != new:
            changed += 1
            print('%s|%s  %-14s -> %s' % (p, row, word, new))
print('words changed:', changed)
