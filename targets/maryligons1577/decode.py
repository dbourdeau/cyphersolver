"""Decode the 129-sign stretch of R3826 (lines 24-25) with the frozen key, one pass, no changes.

  python3 -I decode.py            prints the per-sign decode and the run of letters

Reads cipher.txt and key.tsv in this folder. Signs are counted per line as in the frozen MQS-04 decoder:
"//", "(" and ")" are not signs; "{...}" insertions are read in place; a trailing [?] is dropped from the label.
A null prints ".", a sign with no value in the key prints "?".
"""
import pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
START, END = (24, 12), (25, 59)          # first and last sign of the stretch (line, sign in line)

key = {}
for row in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    f = row.split('\t')
    if len(f) < 8: continue          # the closing note line; sign '#' is a real row
    if f[1] != '-': key[f[0]] = '' if f[1] == 'null' else f[1]

signs = []
for line in (HERE / 'cipher.txt').read_text(encoding='utf-8').splitlines():
    m = re.match(r'(\d+): (.*)', line)
    if not m: continue
    k = 0
    for t in m[2].replace('{', '').replace('}', '').split():
        if t in ('//', '(', ')'): continue
        k += 1
        signs.append((int(m[1]), k, t.replace('[?]', '') or '?'))

i0 = next(i for i, s in enumerate(signs) if s[:2] == START)
i1 = next(i for i, s in enumerate(signs) if s[:2] == END)
stretch = signs[i0:i1 + 1]
out = [(t, key.get(t)) for _, _, t in stretch]
print(f'signs: {len(stretch)}; with no value in key: {sum(v is None for _, v in out)}')
print(' '.join(f'{t}={"?" if v is None else (v or ".")}' for t, v in out))
print(''.join('?' if v is None else (v or '.') for _, v in out))
# AI-checked; no person has checked this by hand.
