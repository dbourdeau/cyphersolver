#!/usr/bin/env python3
"""Decode R7517 with key/key.tsv and count groups and words. Writes reading/decryption.txt (the key's output, unedited).
Run from the folder: python3 scripts/count.py"""
import os, re, collections
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
key = {}
for l in list(open(f'{H}/key/key.tsv', encoding='utf8'))[1:]:
    n, v, b = l.rstrip('\n').split('\t'); key[n] = (v, b)
trans = {l.split('|')[0]: l.rstrip('\n').split('|')[2].split() for l in open(f'{H}/transcription/R7517.txt', encoding='utf8') if l[0] != '#'}
words = [];  dec = ['# R7517: key/key.tsv applied to transcription/R7517_words.txt, unedited. · = null, <n> = no value in the key.']
for l in open(f'{H}/transcription/R7517_words.txt', encoding='utf8'):
    if l[0] == '#' or not l.strip(): continue
    run, body = l.rstrip('\n').split('|', 1)
    assert [t.lstrip('/') for t in body.replace('|', ' ').split()] == trans[run], f'groups differ from R7517.txt in {run}'
    out = []
    for w in body.split('|'):
        toks = w.split(); s = ''; unread = False; real = False; basis = set()
        for t in toks:
            v, b = key[t.lstrip('/')]
            if v == '(null)': s += '·'; continue
            real = True
            if v == '': s += f'<{t}>'; unread = True; continue
            s += v; basis.add('loose' if 'loose' in b else b.split(':')[0].split(' (')[0])
        out.append(s)
        if real: words.append((run, s, unread, basis))
    dec.append(f'{run}\t' + ' '.join(out))
open(f'{H}/reading/decryption.txt', 'w', encoding='utf8').write('\n'.join(dec) + '\n')
g = sum(len(v) for v in trans.values()); gc = collections.Counter()
for v in trans.values():
    for t in v: b = key[t][1]; gc['order, loose, with context' if 'loose' in b else 'gloss (this number is glossed in the letter)' if b.startswith('gloss') else b.split(':')[0].split(' (')[0].split(';')[0].split(',')[0]] += 1
n = len(words); holes = sum(1 for w in words if w[2]); loose = [w[1] for w in words if not w[2] and 'loose' in w[3]]
print(f'groups {g}:'); [print(f'  {v:3d} {k}') for k, v in gc.most_common()]
print(f'cipher words {n}; unread (person numbers, °25 included) {holes}; read {n-holes} = {100*(n-holes)/n:.1f}%')
o25 = sum(1 for w in words if '<o25>' in w[1])
print(f'  with the glossator\'s "Królową" accepted for °25 ({o25} places): {n-holes+o25} = {100*(n-holes+o25)/n:.1f}%')
print(f'  words resting on a loosely ordered syllable (ko, kro, re, sobie): {len(loose)} {loose}; without them {n-holes-len(loose)} = {100*(n-holes-len(loose))/n:.1f}%')
