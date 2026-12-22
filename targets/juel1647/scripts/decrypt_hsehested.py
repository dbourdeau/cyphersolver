"""Applies the archival key (archival_key_260610/sheets) to transcription_hsehested_pass1.txt; prints
decryption_hsehested.txt. Pass 1 has the same 30 numbers as the reconciled file and also keeps 86 and more of the clear words; its
doubtful "60|bo" is the clear word "bo" (reconciled file) and is skipped."""
import os, re
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(H, 'archival_key_260610/sheets/v181_table_blind.tsv'), encoding='utf8')]
letters = [x.lower() for x in rows[0][4:]]
index = {r[k]: i for i, r in enumerate(rows[1:]) for k in (1, 2, 3)}
value = [dict(zip(r[4:], letters)) for r in rows[1:]]
line = [l for l in open(os.path.join(H, 'transcription_hsehested_pass1.txt'), encoding='utf8') if not l.startswith('#')][0]
row, out = None, ''
for tok in re.findall(r'\{[^}]*\}|\d+\|\w+|\d+', line):
    if tok[0] == '{' or '|' in tok: out += ' '
    elif tok in index: row = index[tok]
    elif tok in value[0]: out += value[row][tok]
    else: out += ' [%s] ' % tok
print(re.sub(r' +', ' ', out).strip())
