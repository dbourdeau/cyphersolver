"""Write validation.tsv for docs/_validate.py: one cipher sign per line with the value key.tsv gives it.
Clear text and gaps are left out; code signs ([V. Ex.], [papa], [dolus] ...) are unread ('?'); nulls '-'.

    python mk_validation.py
"""
import csv, re
from pathlib import Path

HERE = Path(__file__).parent
key = {r['sign']: r['value'] for r in csv.DictReader(open(HERE / 'key.tsv', encoding='utf-8'), delimiter='\t', quoting=3)}
out = ['# model: it-cinquecento',
       '# source: r5500_signs.txt, r5553_signs.txt with key.tsv (the contributor\'s key); unread: gaps and code signs',
       '# note: nulls as -; clear text, gaps and deleted signs left out; doubtful signs keep their key value']
for f in ('r5500_signs.txt', 'r5553_signs.txt'):
    for s in open(HERE / f, encoding='utf-8').read().splitlines():
        if not s or s[0] == '#': continue
        for t in re.findall(r'\{[^}]*\}|\[[^\]]*\]|\S+', s.split(' ', 1)[1]):
            if t[0] in '{[': continue
            sign = t.strip('<>').rstrip('?!')
            v = '-' if t.endswith('!') else key[sign]
            out.append(f'{sign}\t{"?" if v.startswith("[") else v}')
(HERE / 'validation.tsv').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
print(len(out) - 3, 'tokens')
