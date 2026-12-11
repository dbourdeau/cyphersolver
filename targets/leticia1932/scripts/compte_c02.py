#!/usr/bin/env python3
# EN: counts reading words by class (certain / {probable} / [restored] / ‹unresolved›), clear words excluded.
"""Décompte des mots de lecture/LECTURE-C02.txt par classe (sûr / {probable} / [restitué] / ‹irrésolu›), clairs « » exclus.
Usage : compte_c02.py LECTURE-C02.txt"""
import re, sys
docs, cur = [], None
for line in open(sys.argv[1], encoding='utf-8'):
    line = line.rstrip('\n')
    if line.startswith('#') or not line.strip():
        continue
    if line.startswith('@'):
        cur = {'id': line[1:].split('|')[0].strip(), 'hdr': line, 'w': {'sur': 0, 'prob': 0, 'rest': 0, 'irr': 0}, 'chars': 0}
        docs.append(cur); continue
    txt = re.sub(r'«[^»]*»', ' ', line)
    for w in txt.split():
        k = 'irr' if '‹' in w else 'rest' if '[' in w else 'prob' if '{' in w else 'sur'
        cur['w'][k] += 1
        cur['chars'] += len(re.sub(r'[^a-zA-Záéíóúñü]', '', w))
tot = {'sur': 0, 'prob': 0, 'rest': 0, 'irr': 0}; tc = 0
print('pièce | mots | sûrs | prob. | restit. | irrés. | % sûrs | lettres | « lu » (>=95 % sûrs et >=300 car.)')
for d in docs:
    n = sum(d['w'].values()); s = d['w']['sur'] / n
    lu = 'oui' if s >= 0.95 and d['chars'] >= 300 else 'non'
    print(f"{d['id']} | {n} | {d['w']['sur']} | {d['w']['prob']} | {d['w']['rest']} | {d['w']['irr']} | {100*s:.1f} | {d['chars']} | {lu}")
    for k in tot: tot[k] += d['w'][k]
    tc += d['chars']
n = sum(tot.values())
print(f"TOTAL | {n} | {tot['sur']} | {tot['prob']} | {tot['rest']} | {tot['irr']} | {100*tot['sur']/n:.1f} | {tc} |")
