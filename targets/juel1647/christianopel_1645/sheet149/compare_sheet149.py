#!/usr/bin/env python3
"""Compare the frozen 1645 key with a blind copy of the sheet unit 260610 image 149.
Usage: python3 -I -B compare_sheet149.py key_1645_frozen.tsv sheet149_blind.tsv
Rules: PROTOCOLE-FEUILLE149.md. Rows are paired by the index numbers read on the sheet, never by the letters."""
import random, sys
IDX = {8: 'I', 9: 'I', 10: 'I', 11: 'II', 12: 'II', 13: 'II', 62: 'III', 63: 'III', 64: 'III'}
norm = lambda s: {'j': 'i', 'v': 'u'}.get(s.strip().lower(), s.strip().lower())
key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if f[0] in ('I', 'II', 'III'):
        key[f[0], int(f[1])] = (norm(f[2]), f[3])
sheet, index = {}, {}
for l in list(open(sys.argv[2], encoding='utf-8'))[1:]:
    f = (l.rstrip('\n').split('\t') + [''] * 6)[:6]
    if f[0] == 'letter' and f[3].strip().isdigit():
        sheet.setdefault(f[1], {}).setdefault(int(f[3]), []).append((norm(f[2]), f[4].strip()))
    elif f[0] == 'letter':
        print('letter cell without a plain number:', f)
    elif f[0] == 'index':
        print('index on sheet:', f[1], f[3], f[4], '|', f[5])
        if f[3].strip().isdigit():
            index.setdefault(int(f[3]), []).append((f[1], f[4].strip()))
# pair rows by the majority of the index numbers
votes = {}
for n, rows in index.items():
    for r, _ in rows:
        if n in IDX:
            votes.setdefault(r, []).append(IDX[n])
pair = {r: max(sorted(set(v)), key=v.count) for r, v in votes.items()}
ok = sum(1 for n in IDX if len(index.get(n, [])) == 1 and index[n][0][1] == 'c' and pair.get(index[n][0][0]) == IDX[n])
print('rows paired:', pair, '| index numbers as in 1645:', ok, 'of 9')
if len(set(pair.values())) < len(pair):
    print('WARNING: two rows paired with one table')
common, dis, only_sheet, doubt, dup = [], [], [], [], []
for r, t in sorted(pair.items()):
    for n, cells in sorted(sheet.get(r, {}).items()):
        if len(cells) > 1:
            dup.append((t, n, cells))
        for v, s in cells:
            k = key.get((t, n))
            if k is None or k[1] == 'o':
                only_sheet.append((t, n, v, s, 'open in key' if k else 'not in key'))
            elif s != 'c':
                doubt.append((t, n, v, k))
            else:
                common.append((t, n, v, k[0], k[1]))
                if v != k[0]:
                    dis.append((t, n, 'sheet ' + v, 'key ' + k[0], k[1]))
seen = {(t, n) for r, t in pair.items() for n in sheet.get(r, {})}
agree = sum(a[2] == a[3] for a in common)
rate = agree / len(common) if common else 0
print(f'common values read without doubt: {len(common)}; equal {agree}; rate {rate:.4f}')
for s in 'gs':
    c = [a for a in common if a[4] == s]
    print(f'  source {s}: {sum(a[2] == a[3] for a in c)} of {len(c)}')
print('disagreements:', dis)
print('doubtful on the sheet, not counted:', doubt)
print('one number twice in a row:', dup)
print('on the sheet only:', only_sheet)
print('in the key only:', sorted((t, n, v[0], v[1]) for (t, n), v in key.items() if (t, n) not in seen))
rng = random.Random(2312)
res = []
for _ in range(5000):
    h = 0
    for t in ('I', 'II', 'III'):
        c = [a for a in common if a[0] == t]
        vals = [a[2] for a in c]
        rng.shuffle(vals)
        h += sum(v == a[3] for v, a in zip(vals, c))
    res.append(h / len(common) if common else 0)
print(f'5000 shuffles inside each row, seed 2312: mean {sum(res)/5000:.4f}, best {max(res):.4f}')
print('PASS' if ok == 9 and rate >= .95 and len(common) >= 60 else 'FAIL')
