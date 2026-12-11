#!/usr/bin/env python3
"""decode.py - mechanical decipherment with key.tsv, unedited.
    python decode.py transcription_1675-04-06_img88-89.txt > decryption_1675-04-06_img88-89.txt
One output line per transcription line. <code> = group with no value in key.tsv; a null prints as '.'; '|' = a number
written in clear; ILL = illegible."""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
key = {}
for line in open(os.path.join(here, 'key.tsv'), encoding='utf-8'):
    line = line.rstrip('\n')
    if not line or line.startswith('#'):
        continue
    code, value = (line.split('\t') + [''])[:2]
    key[code] = value
for n, line in enumerate(open(sys.argv[1], encoding='utf-8'), 1):
    out = []
    for g in line.split():
        if g == '|':
            out.append('|')
        elif g not in key:
            out.append('<' + g + '>')
        else:
            out.append(key[g] if key[g] else '.')
    print(f'{n:02d}  ' + ' '.join(out))
