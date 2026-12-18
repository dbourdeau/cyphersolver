"""Write validation.tsv for docs/_validate.py: one cipher sign per line with the value key.tsv gives it.
Clear text and unexplained signs ([..]) are left out; the probable code sign SQ ({Re de Aragona}) is unread ('?');
nulls '-'; word signs keep their value with spaces removed.

    python mk_validation.py
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).parent
FILES = ('r5564_signs.txt', 'r5565_signs.txt', 'r5582_signs.txt', 'r5583_signs.txt', 'r5584_signs.txt')
PROBABLE = {'SQ'}
key = {r['sign']: r['value'] for r in csv.DictReader(open(HERE / 'key.tsv', encoding='utf-8'), delimiter='\t', quoting=3)}
out = ['# model: it-cinquecento',
       '# source: ' + ', '.join(FILES) + " with key.tsv (the contributor's key); unread: unexplained signs, SQ (probable)",
       '# note: nulls as -; clear text and unexplained signs left out; doubtful signs keep their key value; word signs '
       'keep their value without spaces']
for f in FILES:
    for s in open(HERE / f, encoding='utf-8').read().splitlines():
        if not s or s[0] == '#':
            continue
        for t in re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+', s.split(' ', 1)[1]):
            if t[0] in '{[':
                continue
            sign = t.rstrip('?!')
            v = '-' if t.endswith('!') else key[sign]
            if sign in PROBABLE:
                v = '?'
            out.append(f'{sign}\t{v.replace(" ", "").replace("é", "e").lower() if v not in "-?" else v}')
(HERE / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(len(out) - 3, 'tokens')
