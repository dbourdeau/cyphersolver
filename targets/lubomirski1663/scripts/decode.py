#!/usr/bin/env python3
"""Apply key/key.tsv to transcription/R7519.txt and write reading/decryption.txt, unedited. Run from the folder."""
import os, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
key = {l.split('\t')[0]: l.split('\t')[1] for l in list(open(f'{H}/key/key.tsv', encoding='utf8'))[1:]}
out = ['# R7519: key/key.tsv applied to transcription/R7519.txt, unedited. {..} clear text as written; [..] the group lost in a hole; 78, 79 written [Krol], [Krolowa].']
for l in open(f'{H}/transcription/R7519.txt', encoding='utf8'):
    if l[0] == '#': continue
    lab, groups, _ = l.rstrip('\n').split('|'); s = ''
    for t in re.findall(r'\{[^}]*\}|\[hole\]|\S+', groups):
        s += t if t[0] == '{' else '[..]' if t == '[hole]' else (f'[{key[t]}]' if t in ('78', '79') else key[t])
    out.append(f'{lab}\t{s}')
open(f'{H}/reading/decryption.txt', 'w', encoding='utf8').write('\n'.join(out) + '\n'); print(len(out) - 1, 'lines')
