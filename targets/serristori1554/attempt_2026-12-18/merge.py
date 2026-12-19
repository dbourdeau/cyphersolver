"""Merge the Sonnet thirds into one digit string per line (overlap found by longest suffix/prefix match, up to 8
figures). Uncertain [a/b] keeps the first reading and is logged; '?' kept. Writes transcription_raw.txt."""
import re, sys
from collections import OrderedDict

def clean(s):
    s = re.sub(r'\{[^}]*\}', '', s)
    s = re.sub(r'\(.*?\)', '', s)
    s = re.sub(r'\[([0-9?])(?:/[0-9?])*\]', r'\1', s)
    return re.sub(r'[^0-9?b]', '', s)

def merge(a, b):
    for k in range(min(8, len(a), len(b)), 1, -1):
        if a[-k:] == b[:k]:
            return a + b[k:], k
    return a + '|' + b, 0

import os
OUT = os.environ.get('MERGE_OUT', 'transcription_raw.txt')
lines = OrderedDict()
for fn in sys.argv[1:]:
    for ln in open(fn, encoding='utf-8'):
        m = re.match(r'(\w+?)_L(\d+)_(\d):\s*(.*)', ln.strip())
        if not m:
            continue
        key = f'{m.group(1)} L{int(m.group(2)):02d}'
        lines.setdefault(key, {})[int(m.group(3))] = clean(m.group(4))
out = []
for key, parts in lines.items():
    s = parts.get(1, '')
    ks = []
    for t in (2, 3):
        if t in parts and parts[t]:
            s, k = merge(s, parts[t]); ks.append(k)
    out.append(f'{key}\t{s}\t# overlaps {ks}')
open(OUT, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n'.join(out))
