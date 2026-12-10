"""Apply key.tsv to transcription.txt; write decryption.txt. python decode.py"""
import os
here = os.path.dirname(os.path.abspath(__file__))
key = {}
for l in open(os.path.join(here, 'key.tsv'), encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    f = l.rstrip('\n').split('\t')
    key[f[0]] = f[1]
out = ['# Decryption: key.tsv applied to transcription.txt by decode.py, nothing edited. [x] = tentative token (? in the transcription);',
       '# cancelled tokens (_) dropped; / gives a space. Syllables may run across a space or a line end.']
for l in open(os.path.join(here, 'transcription.txt'), encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    lab, toks = l.rstrip('\n').split('\t')
    s = ''
    for t in toks.split():
        if t == '/':
            s += ' '
            continue
        tent = t.startswith('?')
        t = t.lstrip('?')
        if t.endswith('_'):
            continue
        v = key[t]
        s += '[' + v + ']' if tent else v
    out.append(lab + '\t' + ' '.join(s.split()))
open(os.path.join(here, 'decryption.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
