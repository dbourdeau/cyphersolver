# Writes validation.tsv for docs/_validate.py: one cipher sign per line with the letter the reading gives it.
# Only words the key gives as read (status read, reading/letterN_words.tsv) carry values; every other word is a gap ('?').
# Code numbers and clear text are left out. Run from the target folder: python3 scripts/make_validation.py
import csv, unicodedata
def signs(w):
    w = unicodedata.normalize('NFC', w); out = []; i = 0
    while i < len(w):
        c = w[i]
        if i + 1 < len(w) and unicodedata.combining(w[i + 1]): c += w[i + 1]; i += 1
        out.append(c); i += 1
    return out
lines = ['# model: de-1640s', '# source: reading/letter1_words.tsv, letter2_words.tsv, letter3_words.tsv (status read only)',
         '# note: German reciprocal letter-swap alphabet; one cipher sign per line; words not read by the key are gaps']
n = 0
for L in (1, 2, 3):
    for r in csv.DictReader(open(f'reading/letter{L}_words.tsv', encoding='utf-8'), delimiter='\t'):
        if r['status'] in ('code', 'clear', 'cont'): continue
        sg, pl = signs(r['cipher']), signs(r['key_output'])
        if r['status'] == 'read' and len(sg) == len(pl):
            for a, b in zip(sg, pl): lines.append(f'{a}\t{b}'); n += 1
        else:
            for a in sg: lines.append(f'{a}\t?')
open('validation.tsv', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print(n, 'read signs')
