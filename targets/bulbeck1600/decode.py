"""Writes decryption.txt: key.tsv applied to transcription.txt sign by sign, nothing edited (README: the decryption is
the unedited output of the key). Clear text passes through in [brackets]; a word that runs on into the next line is
given whole on the line where it begins (replay.words()). Run: python3 decode.py"""
import os, re
import replay
HERE = os.path.dirname(os.path.abspath(__file__))
K = replay.key()
joined = {}
for lab, w in replay.words():
    joined.setdefault(lab, []).append(''.join(replay.value(u, K) or '?' for u in replay.units(w)))
out = ['# Bülbeck cipher (catalogue 11859): unedited output of key.tsv on transcription.txt, sign by sign (decode.py).',
       '# Cipher words in the key\'s letters (u for u/v, i for i/j, nn for 7̄, ? for a sign with no value); clear text in [ ] as transcribed.',
       '# A word that runs on into the next line is given whole on its first line; notes (#) of the transcription are left out.']
for line in open(os.path.join(HERE, 'transcription.txt'), encoding='utf-8'):
    if re.match(r'# (f|c8|v2|words)', line) and ':' in line and 'ORKA' in line:
        out.append(''); out.append(line.rstrip('\n'))
    if line.startswith('#') or ': ' not in line:
        continue
    lab, rest = line.rstrip('\n').split(': ', 1)
    clear = re.findall(r'\[[^\]]*\]', rest)
    ws = joined.get(lab, [])
    if not ws:
        ws = ['(its signs are given with the word that runs on into this line, on the line before)']
    out.append(f'{lab}: ' + ' '.join(ws) + ('    ' + ' '.join(clear) if clear else ''))
open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len([l for l in out if l and not l.startswith('#')]), 'lines')
