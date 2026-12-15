"""Apply key.tsv to transcription.txt sign by sign; write decryption.txt. Run from anywhere: python decode.py"""
import os
here = os.path.dirname(os.path.abspath(__file__))
key = {}
for l in open(os.path.join(here, 'key.tsv'), encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    f = l.rstrip('\n').split('\t')
    key[f[0]] = f[1]
out = ['# Decryption: key.tsv applied to transcription.txt sign by sign (decode.py), nothing edited.']
for l in open(os.path.join(here, 'transcription.txt'), encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    lab, sig = l.rstrip('\n').split('\t')
    out.append(lab + '\t' + ''.join(key.get(c, c) for c in sig))
open(os.path.join(here, 'decryption.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
