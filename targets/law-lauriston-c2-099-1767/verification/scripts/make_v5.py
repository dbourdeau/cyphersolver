"""Convertit K_glosses_partial.tsv (pondichery1759, V5) en clé code(s) -> valeur selon le PREREG.
usage: make_v5.py IN OUT"""
import sys
rank = {'human-confirmed': 4, 'sure': 3, 'probable': 2, 'doubtful': 1}
best = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    f = l.rstrip('\n').split('\t')
    codes, gloss, grade = f[0].strip(), f[1].strip(), f[2].strip()
    val = gloss.split('/')[0].strip()
    r = rank.get(grade, 0)
    if codes not in best or r > best[codes][1]: best[codes] = (val, r)
with open(sys.argv[2], 'w', encoding='utf-8') as o:
    o.write('group\tvalue\n')
    for c, (v, r) in best.items(): o.write(f'{c}\t{v}\n')
