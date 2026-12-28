"""Decode signs.txt with key.tsv, print each line and the counts. SLIPPER is both d and dh, as in Arabic without dots."""
import csv, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K = {}
for r in csv.DictReader(open('key.tsv', encoding='utf8'), delimiter='\t'): K.setdefault(r['sign'], []).append(r['plain'])
n = w = 0; seen = set()
for l in open('signs.txt', encoding='utf8'):
    if l[0] == '#': continue
    g = [x.split() for x in l[2:].split('|')]; w += len(g)
    for x in g: n += len(x); seen |= set(x)
    print(l[0], ' | '.join(''.join('/'.join(K[s]) if len(K[s]) == 1 else '(' + '/'.join(K[s]) + ')' for s in x) for x in g))
print(n, 'signs,', len(seen), 'different,', w, 'groups')
