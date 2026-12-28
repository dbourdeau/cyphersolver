#!/usr/bin/env python3
"""python3 -I -B decode.py : writes decryption.txt and bounds.txt (alphabetical place of the dictionary codes)."""
import csv

import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('measure', HERE / 'measure.py')
measure = importlib.util.module_from_spec(spec)
spec.loader.exec_module(measure)


def tsv(path):
    return list(csv.DictReader(path.read_text(encoding='utf-8').splitlines(), delimiter='\t'))


rows = measure.table()
KEY = {r['code']: r['plain'] for r in rows}
EXT = {r['code']: r['plain'] for r in tsv(HERE.parent / 'agp1p7_extension_1889_1909' / 'new_keys.tsv')}
PREV = {r['code']: r['value'] for r in tsv(HERE.parent / 'dli13_1890' / 'new_values.tsv')}
NEW = {r['code']: r['value'] for r in tsv(HERE / 'new_values.tsv')}
OPEN = {r['code']: r['likely'] for r in tsv(HERE / 'open.tsv')}

out = ['# code=value: 1886 table (KEY_FROZEN); *: proposed in the 1889-1909 extension; ~: ../dli13_1890;',
       '# +: read from the clear text here (new_values.tsv); ?: likely but not settled (open.tsv). Words left in clear stand bare.']
for doc, tokens in measure.telegrams().items():
    line = []
    for t in tokens:
        if t.startswith('='):
            line.append(t[1:])
        elif t == 'qq':
            line.append('[plural]')
        elif t in KEY:
            line.append(f'{t}={KEY[t]}')
        elif t in NEW:
            line.append(f'{t}=+{NEW[t]}')
        elif t in OPEN:
            line.append(f'{t}=?{OPEN[t]}')
        elif t in PREV:
            line.append(f'{t}=~{PREV[t]}')
        elif t in EXT:
            line.append(f'{t}=*{EXT[t]}')
        else:
            line.append(f'{t}=(not read)')
    out.append(f'DLI.13.{doc}.1: ' + ' | '.join(line))
(HERE / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')

words = sorted((int(r['code']), r['plain']) for r in rows if r['kind'] == 'word' and r['code'].isdigit())
bounds = []
for code, value in NEW.items():
    n = int(code)
    if n < 450:
        continue
    low = [w for w in words if w[0] < n][-1]
    high = next((w for w in words if w[0] > n), ('-', 'zzz (end of the dictionary; special codes follow)'))
    ok = 'in order' if low[1] <= value <= high[1] else 'OUT OF ORDER'
    bounds.append(f'{code} {value}: between {low[0]} {low[1]} and {high[0]} {high[1]}: {ok}')
(HERE / 'bounds.txt').write_text('\n'.join(bounds) + '\n', encoding='utf-8')
