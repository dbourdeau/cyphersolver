"""Decode Carta 134's enciphered passage with key.tsv and count the words read.
A word counts as read when the FIRST value of every sign gives it. A word that needs a second value of a sign
(20 = d, e = u) is reported as "second value" and counted as a hole, as the README asks.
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
        lit = ''.join(key[s][0] for s in g.split('.'))
        first = lit.replace('v', 'u') == w.replace('v', 'u')   # u/v are one letter
        ok = first
        read += ok
        state = 'read' if first else ('HOLE (second value)' if w in readings(g) else 'HOLE')
        shown = '-'.join(key[s][0] for s in g.split('.'))
        print(f'{g:28} {shown:22} {w:12} {state}')
print(f'{read} of {total} enciphered words read ({read/total:.0%})')
