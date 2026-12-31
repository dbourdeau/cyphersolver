"""Decode Carta 134's enciphered passage with key.tsv and count the words read.
A group counts as read when the key's value for every sign gives the word (any listed value of a sign may be used).
Run: python verify.py"""
import csv, itertools, os
here = os.path.dirname(os.path.abspath(__file__))
key = {r['sign']: r['plain'].split('/') for r in csv.DictReader(open(os.path.join(here, 'key.tsv')), delimiter='\t')}
# (cipher group as written, its words); '|' marks where a two-word group splits
groups = [
 ('26.8.20.10.17.5.15', ['vilhaco']), ('55.12.z.3.19.14.x.24.12.y', ['pretendera']),
 ('2.22.20.23.3.17.12', ['dilatar']), ('y|m.25.4.f.17', ['a', 'nossa']), ('11.y.r', ['paz']),
 ('55.17.12.23', ['para']), ('14.d.f', ['nos']), ('16.17.ff.z.12', ['faser']), ('5.z.x.d.12', ['ceder']),
 ('x.z|55.52.15.26.y', ['de', 'prova']), ('20.25|f.24.e', ['do', 'seu']),
 ('3.17.20.tt.19.m.a.d', ['tallento']),
]
def readings(g):
    opts = [key[s] for s in g.split('.')]
    return {''.join(p) for p in itertools.product(*opts)}
read = 0; total = 0
for grp, words in groups:
    for g, w in zip(grp.split('|'), words):
        total += 1
        ok = w in readings(g)
        read += ok
        lit = '-'.join(key[s][0] for s in g.split('.'))
        print(f'{g:28} {lit:22} {w:12} {"read" if ok else "HOLE"}')
print(f'{read} of {total} enciphered words read ({read/total:.0%})')
