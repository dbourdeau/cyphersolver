"""SWET 1921: take off the frame, undo the columns, read the pairs. Standard library only.
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import json, pathlib, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
K = json.loads(rd('key.json')); order = K['order_089']
table = dict(l.split('\t')[:2] for l in rd('key.tsv').splitlines()[1:])
g = ' '.join(l for l in rd('transcription.txt').splitlines() if not l.startswith('#')).split()[1:]
n, body = 25, []
for i, x in enumerate(g):                      # the counters 00025, 00050 are not text
    if i > 5 and x == f'{n:05d}': n += 25
    else: body.append(x)
body.insert(K['lost_group_before_body_index'], '?????')
body = body[:-3] + body[-1:]                   # two late indicator groups stand before the last group
s = ''.join(x[:2] + x[3:] if i < 10 else x for i, x in enumerate(body))[:-K['fill']]
assert len(s) == K['digits'], len(s)
row, p = [''] * len(s), 0
for col in order:
    for i in range(col, len(s), len(order)): row[i] = s[p]; p += 1
r = ''.join(row)
text = ''.join(table.get(r[i:i + 2], '?') for i in range(0, len(r), 2))
out, f = '# Output of the key, not corrected. ? = a pair with a lost figure or without a value.\n' + text + '\n', H / 'decryption.txt'
if '--check' in sys.argv:
    ok = f.read_text(encoding='utf-8') == out
    print('same' if ok else 'DIFFERS', len(s), 'figures'); sys.exit(not ok)
f.write_text(out, encoding='utf-8', newline='\n')
