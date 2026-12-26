"""Apply key.tsv to transcription.txt. Grades clerk and rule are used; a number graded placed, open, or with a doubtful or
lost figure gives #. A word is whole when every number of it has a value. Where the key has two cuts (al/all) the first is
printed. Two numbers are written with one figure wrong in one place and are read otherwise in reading.md (see HOLES).
Run: python decode.py [--write]"""
import csv, re, sys, collections
from pathlib import Path
H = Path(__file__).resolve().parent
key = {r['number']: r['value'] for r in csv.DictReader((H / 'key.tsv').open(encoding='utf-8'), delimiter='\t') if r['grade'] in ('clerk', 'rule')}
# places where the number on the page has a value that is not the word meant (one figure differs), by document and row
HOLES = {('no28', '0211R.05', '1229'), ('private', '329L02', '1177'), ('no44', '0370R.05', '219')}
tot, whole, out = collections.Counter(), collections.Counter(), []
for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or not l.strip(): continue
    d, row, *ws = l.split(' '); r = []
    for w in ws:
        v = [key.get(n, '#') if n.isdigit() and (d, row, n) not in HOLES else '#' for n in re.split(r'(?<=[\d\]?])\.(?=[\d\[])', w)]
        tot[d] += 1; whole[d] += '#' not in v
        r.append('.'.join(x.split('/')[0].replace(' ', '_') for x in v))
    out.append(f'{d} {row} ' + ' '.join(r))
head = [f'# {d}: {whole[d]} of {tot[d]} words whole ({whole[d] / tot[d]:.3f})' for d in tot]
head.append(f'# all: {sum(whole.values())} of {sum(tot.values())} ({sum(whole.values()) / sum(tot.values()):.3f})')
print('\n'.join(head))
if '--write' in sys.argv: (H / 'decryption.txt').write_text('\n'.join(head + out) + '\n', encoding='utf-8', newline='\n')
