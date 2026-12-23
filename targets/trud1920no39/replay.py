"""Decode radiogram no. 39 with the published TRUD table at shift 0 and recount. python3 targets/trud1920no39/replay.py

units.tsv cuts the received figures into words: a zero after a word is a pad, "-" means no pad. The script checks that
the units use every figure of transcription.txt, that each unit marked exact decodes to its word with the table as
published, and that profile.json carries the same count. --write refreshes decryption.txt."""
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FROZEN = HERE.parent / 'trud1920' / 'frozen'
TABLE = (json.loads((FROZEN / 'key.json').read_text(encoding='utf-8'))['final']
         | json.loads((FROZEN / 'key_667.json').read_text(encoding='utf-8'))['added'])

received = ''.join(g for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
                   if not line.startswith('#') for g in line.split())
with (HERE / 'units.tsv').open(encoding='utf-8') as handle:
    rows = list(csv.DictReader(handle, delimiter='\t'))
assert ''.join(r['digits'] + r['pad'].replace('-', '') for r in rows) == received
out, exact = ['# published TRUD table, shift 0; # = pair with no value; one line per word'], 0
for r in rows:
    d = r['digits']
    pairs = [d[i:i + 2] for i in range(0, len(d), 2)]
    plain = ''.join(TABLE.get(p, '#') for p in pairs)
    if r['status'] == 'exact':
        assert plain == r['word'], r
        exact += 1
    out.append(plain)
text = '\n'.join(out) + '\n'
if '--write' in sys.argv:
    (HERE / 'decryption.txt').write_text(text, encoding='utf-8')
assert (HERE / 'decryption.txt').read_text(encoding='utf-8').replace('\r', '') == text
entry = json.loads((HERE / 'profile.json').read_text(encoding='utf-8'))['outcome']['texts'][0]
assert (entry['cipher_words'], entry['holes']) == (len(rows), len(rows) - exact)
assert entry['read_share'] == round(exact / len(rows), 3)
print(f'{len(received)} figures, all used; {exact} of {len(rows)} words exact ({exact / len(rows):.1%})')
