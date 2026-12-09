"""Mechanical decryption of the 13 Oct 1798 letter (transcription_1798.tsv) with key.tsv plus key_addendum_1798.tsv.

    python decode_1798.py          # prints the decryption; writes decryption_1798.txt

One row per cipher word. Each group gets its key value; a group not in the key prints "-"; a group with a digit hidden
in the binding ([?]) prints "?"; "&c&c&c&c" is written in clear and copied. Nothing is edited (README Conventions,
the decryption is the unedited output of the key). Standard library only.
"""
import re
from pathlib import Path

HERE = Path(__file__).parent


def load(name):
    k = {}
    for line in open(HERE / name, encoding='utf-8'):
        if line.startswith('#') or line.startswith('group\t') or not line.strip():
            continue
        g, v = line.rstrip('\n').split('\t')[:2]
        k[g] = v
    return k


key = load('key.tsv')
key.update(load('key_addendum_1798.tsv'))
out = ['# decryption of transcription_1798.tsv with key.tsv + key_addendum_1798.tsv (decode_1798.py); - = group not in the key,\n'
       '# ? = digit hidden in the binding; columns: word, where, groups, key output']
for line in open(HERE / 'transcription_1798.tsv', encoding='utf-8'):
    if line.startswith('#') or line.startswith('word\t') or not line.strip():
        continue
    word, where, groups = line.rstrip('\n').split('\t')[:3]
    vals = []
    for tok in re.findall(r'&c(?:&c)*|[\d\[\]?]+', groups):
        if tok.startswith('&'):
            vals.append(tok)
        elif '[?]' in tok:
            vals.append('?')
        else:
            vals.append(key.get(tok, '-'))
    out.append('\t'.join((word, where, groups, ' '.join(vals))))
text = '\n'.join(out) + '\n'
(HERE / 'decryption_1798.txt').write_text(text, encoding='utf-8', newline='\n')
print(text, end='')
