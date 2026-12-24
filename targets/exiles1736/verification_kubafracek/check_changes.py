#!/usr/bin/env python3
"""Apply corrections.tsv to ../transcription.txt and see what changes under ../key.tsv.

Prints: (1) every correction, applied once in its row; (2) the letters of ../decryption.txt against the letters
decoded from the blind transcription; (3) every reading of the code groups as undotted letters of the key.
Writes transcription_v2.txt with --write; otherwise writes nothing.  python check_changes.py [--write]
"""
import pathlib, re, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = pathlib.Path(__file__).resolve().parent
UP = HERE.parent
rd = lambda p: p.read_text(encoding='utf-8')
key = dict(l.split('\t') for l in rd(UP / 'key.tsv').splitlines()[1:] if l.strip())

# 1
rows = rd(UP / 'transcription.txt').splitlines()
n = 0
for l in rd(HERE / 'corrections.tsv').splitlines():
    if l.startswith('#') or l.startswith('row\t'):
        continue
    row, kind, a, b, _ = l.split('\t')
    i = next(i for i, r in enumerate(rows) if r.startswith(row + ' '))
    assert rows[i].count(a) == 1, (row, a, rows[i])
    rows[i] = rows[i].replace(a, b); n += 1
print('corrections applied:', n)
if '--write' in sys.argv:
    head = '# ../transcription.txt with the 12 changes of corrections.tsv (1 sign, 11 word divisions); made by check_changes.py --write.'
    (HERE / 'transcription_v2.txt').write_text('\n'.join([head] + rows) + '\n', encoding='utf-8', newline='\n')

# 2
def letters(t):
    return ''.join(c for c in t.lower() if c.isalpha() or c in '[]0123456789')
dec = {}
for l in rd(UP / 'decryption.txt').splitlines():
    m = re.match(r'p(\d)\.(\d+) (.*)', l)
    if m:
        dec[(int(m[1]), int(m[2]))] = letters(re.sub(r'<<.*?>>|<<.*$', '', m[3]))
same = diff = 0
for l in rd(HERE / 'blind_transcription.txt').splitlines():
    if l.startswith('#') or not l:
        continue
    k, v = l.split('\t')
    p, q = map(int, k[1:].split('.'))
    out = ''.join(key.get(t, f'[{t}]') for t in re.findall(r'\d+', v))
    if letters(out) == dec[(p, q)]:
        same += 1
    else:
        diff += 1
        print(f'  p{p}.{q:02d} decoded {out} / decryption.txt {dec[(p, q)]}')
print(f'cipher rows decoded alike: {same}, different: {diff}')

# 3
def splits(s):
    if not s:
        yield ''
    for i in range(1, len(s) + 1):
        if s[:i] in key:
            for r in splits(s[i:]):
                yield key[s[:i]] + r
for g in '125 455 142 156 675 145 175 195 289 505 613 715 5455 435 4345'.split():
    print(f'  {g}: as undotted letters', ', '.join(splits(g)) or 'none')
