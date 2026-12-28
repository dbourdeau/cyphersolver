#!/usr/bin/env python3
"""python3 -I -B decode.py : writes decryption.txt and checks the alphabetical place of new_values.tsv."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def tsv(path):
    return list(csv.DictReader(path.read_text(encoding='utf-8').splitlines(), delimiter='\t'))


rows = tsv(HERE.parent / 'KEY_FROZEN.tsv')
KEY = {r['code']: r['plain'] for r in rows}
EXT = {r['code']: r['plain'] for r in tsv(HERE.parent / 'agp1p7_extension_1889_1909' / 'new_keys.tsv')}
NEW = {r['code']: r['value'] for r in tsv(HERE / 'new_values.tsv')}
docs = {}
for r in tsv(HERE / 'groups.tsv'):
    if r['doc'] != 'DLI.13.2491.1':
        docs.setdefault(r['doc'], []).append(r)
out = ['# code=value: 1886 table (KEY_FROZEN); *: proposed in the 1889-1909 extension; +: read from the clear text here; ?: none']
for doc, groups in docs.items():
    line = []
    for r in groups:
        t = r['token']
        if r['kind'] == 'clear':
            line.append(t)
        elif r['kind'] == 'plural':
            line.append('[plural]')
        elif t in KEY:
            line.append(f'{t}={KEY[t]}')
        elif t in EXT:
            line.append(f'{t}=*{EXT[t]}')
        elif t in NEW:
            line.append(f'{t}=+{NEW[t]}')
        else:
            line.append(f'{t}=?')
    out.append(f'{doc}: ' + ' | '.join(line))
(HERE / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')

# Alphabetical check of the dictionary part (codes above 450).
words = sorted((int(r['code']), r['plain']) for r in rows if r['kind'] == 'word' and r['code'].isdigit())
for code, value in NEW.items():
    n = int(code)
    if n < 450:
        continue
    low = [w for w in words if w[0] < n][-1]
    high = [w for w in words if w[0] > n][0]
    ok = low[1] <= value <= high[1]
    print(f'{code} {value}: between {low[0]} {low[1]} and {high[0]} {high[1]}: {"in order" if ok else "OUT OF ORDER"}')
