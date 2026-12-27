"""SWET 1921: take off the frame, apply the typed figures of collation.tsv, undo the columns, read the pairs. Standard library only.
    python decode.py            write decryption-582.txt and decryption-586.txt
    python decode.py --check    compare with them
    python decode.py --hand     print the output of the handwritten copies alone"""
import csv, json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
rd = lambda n: (H / n).read_text(encoding='utf-8')
K = json.loads(rd('key.json')); order = K['order_028']
table = dict(l.split('\t')[:2] for l in rd('key.tsv').splitlines()[1:])
coll = list(csv.reader(rd('collation.tsv').splitlines()[1:], delimiter='\t'))
bad = 0
for m, c in K['messages'].items():
    g = re.sub(r'\{.*?\}', '', ''.join(l + ' ' for l in rd(f'transcription-{m}.txt').splitlines() if not l.startswith('#'))).split()[1:]
    n, body = 25, []
    for i, x in enumerate(g):                      # the counters 00025, 00050 ... are not text
        if i > 5 and x == f'{n:05d}': n += 25
        else: body.append(x)
    if '--hand' not in sys.argv:
        for mm, k, d, a, b in coll:
            if mm == m:
                k, d = int(k) - 1, int(d) - 1
                assert body[k][d] == a, (m, k, d, body[k])
                body[k] = body[k][:d] + b + body[k][d + 1:]
    body.insert(c['lost_group_before_body_index'], '?????')
    body = body[:-3] + body[-1:]                   # two late indicator groups stand before the last group
    s = ''.join(x[:2] + x[3:] if i < 10 else x for i, x in enumerate(body))[:-c['fill']]
    assert len(s) == c['digits'], (m, len(s))
    row, p = [''] * len(s), 0
    for col in order:
        for i in range(col, len(s), len(order)): row[i] = s[p]; p += 1
    r = ''.join(row)
    text = ''.join(table.get(r[i:i + 2], '?') for i in range(0, len(r), 2))
    f = H / f'decryption-{m}.txt'
    out = '# Output of the key, not corrected. ? = a pair with a lost figure or without a value.\n' + text + '\n'
    if '--hand' in sys.argv: print(m, text)
    elif '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == out; bad |= not ok
        print(m, 'same' if ok else 'DIFFERS', len(s), 'figures')
    else: f.write_text(out, encoding='utf-8', newline='\n')
sys.exit(bad)
