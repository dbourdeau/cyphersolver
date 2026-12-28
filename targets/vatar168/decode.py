"""Decode signs.txt with key.tsv, print each line and the counts."""
import collections, csv, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K = {r['sign']: r['plain'] for r in csv.DictReader(open('key.tsv', encoding='utf8'), delimiter='\t')}
c = collections.Counter()
for l in open('signs.txt', encoding='utf8'):
    if l[0] == '#': continue
    x = l[2:].split(); c.update(x); print(l[0], ''.join(K[s] for s in x))
print(sum(c.values()), 'signs,', len(c), 'different:', ', '.join(f'{K[s]} {n}' for s, n in c.most_common()))
