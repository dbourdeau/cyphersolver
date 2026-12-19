"""Replay a working key over coded rows (issues #2688, #2689; Jakub Frąckiewicz's keys and rows).

  python decode.py <key.json> <rows.txt>

Each 'NN CT ...' row is decoded label by label: a single '/' is a word break (dropped here, as in the posted
output), '{...}' is a clear insertion copied as is, an empty value is a null. The decoded row is compared with the
posted 'PT' row (spaces ignored) and the script prints how many rows agree.
"""
import json
import sys

key = json.load(open(sys.argv[1], encoding='utf-8'))
rows = [l.rstrip('\n') for l in open(sys.argv[2], encoding='utf-8') if not l.startswith('#')]
ok = n = 0
for i, l in enumerate(rows):
    head = l.split()
    if len(head) < 2 or head[1] != 'CT':
        continue
    out = []
    for t in head[2:]:
        if t == '/':
            out.append(' ')
        elif t.startswith('{'):
            out.append(t)
        else:
            out.append(key[t])
    got = ''.join(out)
    pt = rows[i + 1].split(None, 1)[1] if i + 1 < len(rows) and rows[i + 1].split()[:1] == ['PT'] else None
    n += 1
    same = pt is not None and got.replace(' ', '') == pt.replace(' ', '')
    ok += same
    print(head[0], 'ok' if same else 'DIFF', got)
print(f'{ok}/{n} rows agree with the posted output')
