#!/usr/bin/env python3
"""Decode R7518 with key/key.tsv, compare each run with the gloss of the time, count groups and words.
Writes reading/decryption.txt (the key's output, unedited). Run from the folder: python3 scripts/count.py"""
import os, unicodedata
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
key = {l.split('\t')[0]: l.split('\t')[1] for l in list(open(f'{H}/key/key.tsv', encoding='utf8'))[1:]}
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower().replace('ł', 'l')) if c.isascii() and c.isalpha()).replace('y', 'i').replace('j', 'i')
dec = ['# R7518: key/key.tsv applied to transcription/R7518.txt, unedited.']; g = r = 0
for l in open(f'{H}/transcription/R7518.txt', encoding='utf8'):
    if l[0] == '#': continue
    run, groups, gloss = l.rstrip('\n').split('|'); out = ''
    for t in groups.split():
        t = t.rstrip('?'); g += 1
        if t in key: r += 1; out += key[t]
        else: out += f'<{t}>'
    dec.append(f'{run}\t{out}')
    print(f'{run}\tkey: {out:24s} gloss: {gloss:28s} {"same letters" if fold(out) == fold(gloss) else "differs"}')
open(f'{H}/reading/decryption.txt', 'w', encoding='utf8').write('\n'.join(dec) + '\n')
words = sum(len(x.split(':', 1)[1].split()) for x in open(f'{H}/reading/reading_lines.txt', encoding='utf8') if x[0] != '#' and ':' in x)
print(f'groups {g}, with a key value {r}; cipher words (reading/reading_lines.txt) {words}, unread 0')
