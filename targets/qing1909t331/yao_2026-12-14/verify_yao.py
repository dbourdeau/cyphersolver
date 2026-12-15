"""Checks of the files sent by Jason Yao (issues #2175, #2182, #2184, 14 Dec 2026) against this folder.

Run from this folder: python -X utf8 verify_yao.py   (standard library only; reads the files here and ../key.tsv,
../decryption.txt, ../hong7150/key_hong7150.tsv; writes conflicts_with_main.tsv and hong_2184_unpacked.tsv).
It reproduces arithmetic and cross-consistency only. It does not look at a scan, and it does not change key.tsv.
"""
import csv, json, os, re, collections

H = os.path.dirname(os.path.abspath(__file__))
UP = os.path.dirname(H)


def tsv(path, skip_comments=False):
    with open(path, encoding='utf8', newline='') as f:
        lines = [l for l in f if not (skip_comments and l.startswith('#'))]
    return list(csv.DictReader(lines, delimiter='\t'))


main = {r['code']: r for r in tsv(os.path.join(UP, 'key.tsv'))}
h7150 = {}
for l in open(os.path.join(UP, 'hong7150', 'key_hong7150.tsv'), encoding='utf8'):
    if l.startswith('#') or l.startswith('code'):
        continue
    p = l.rstrip('\n').split('\t')
    h7150[p[0]] = p[1]            # '—' = no value

conflicts = []

# ---- #2175: 118-group reconciliation against decryption.txt ----
rec = tsv(os.path.join(H, 'qing1909t331_118groups_reconciliation.tsv'))
dec = [l.rstrip('\n').split('\t') for l in open(os.path.join(UP, 'decryption.txt'), encoding='utf8')]
body = [r for r in dec[10:] if len(r) == 3 and r[2] in ('C', 'P', 'U')][:118]
assert len(rec) == len(body) == 118
before = collections.Counter(r[2] for r in body)
same = all(r['status_before'] == b[2] for r, b in zip(rec, body))
trans = collections.Counter((r['status_before'], r['status_after']) for r in rec)
after = collections.Counter(r['status_after'] for r in rec)
print('2175: main grades', dict(before), '| his "before" equals decryption.txt group by group:', same)
print('2175: transitions', dict(trans))
print('2175: after', dict(after), '%.1f%%' % (100 * after['C'] / 118), '(contributor count, not adopted)')
print('2175: groups whose upgrade rests on a docket summary or a sibling docket (maintainers decide):',
      sum(1 for r in rec if r['status_before'] == 'P' and r['status_after'] == 'C'))

# ---- #2182: key ----
k82 = tsv(os.path.join(H, 'hong_2182_key.tsv'))
print('2182: key rows', len(k82), 'distinct codes', len({k['code'] for k in k82}), 'distinct characters',
      len({k['char'] for k in k82}), dict(collections.Counter(k['basis'] for k in k82)))
for k in k82:
    c, ch = k['code'], k['char']
    if c in main and main[c]['reading'] != ch:
        conflicts.append(('2182', c, ch, 'key.tsv ' + main[c]['reading'] + ' (' + main[c]['grade'] + ')', k['basis']))
    if c in h7150 and h7150[c] not in ('—', ch):
        conflicts.append(('2182', c, ch, 'hong7150 key ' + h7150[c], k['basis']))
# strict shares from his provisional readings: characters outside [...] over all tokens
tot = fixed = 0
for r in tsv(os.path.join(H, 'hong_2182_provisional_readings.tsv')):
    txt = list(r.values())[-1]
    toks = re.findall(r'\[[^\]]*\]|.', txt)
    f = sum(1 for t in toks if not t.startswith('['))
    tot += len(toks); fixed += f
    print('2182:', r['catalogue'], len(toks), f, '%.1f%%' % (100 * f / len(toks)))
print('2182: all five', fixed, tot, '%.1f%%' % (100 * fixed / tot))

# ---- #2184: unpack the five-digit groups, compare with the used-values table ----
grids = json.load(open(os.path.join(H, 'hong_2184_5digit_groups.json'), encoding='utf8'))
k84 = {k['code']: k for k in tsv(os.path.join(H, 'hong_2184_used_values.tsv'))}
body84 = {}
for n, g in grids.items():
    d = ''.join(g)
    c = [d[i:i + 4] for i in range(0, len(d), 4)]
    if n == '7154':
        c = c[:18]          # 000 pad
    if n in ('7155', '7156'):
        c = c[1:]           # 3163 = 洪 in clear
    body84[n] = c
    print('2184:', n, len(g), 'five-digit groups,', len(d), 'digits ->', len(c), 'body codes')
# 2199 control: its first codes equal 7155's first five
print('2184: 2199 first 4 codes after 3163 equal 7155:', ''.join(grids['2199'])[:20] == ''.join(grids['7155'])[:20])
allc = []
out = open(os.path.join(H, 'hong_2184_unpacked.tsv'), 'w', encoding='utf8', newline='')
w = csv.writer(out, delimiter='\t', lineterminator='\n')
w.writerow(['telegram', 'pos', 'code', 'character_or_hole', 'fixed_by_parallel (contributor)'])
for n in ('2199', '7154', '7155', '7156', '7157'):
    for i, c in enumerate(body84[n], 1):
        k = k84.get(c)
        w.writerow([n, i, c, k['char'] if k else '', k['fixed_by_parallel'] if k else ''])
    if n != '2199':
        allc += body84[n]
out.close()
yes = collections.Counter()
for n in ('7154', '7155', '7156', '7157'):
    f = sum(1 for c in body84[n] if k84[c]['fixed_by_parallel'] == 'yes')
    yes[n] = f
    print('2184:', n, len(body84[n]), f, '%.1f%%' % (100 * f / len(body84[n])))
print('2184: total', sum(yes.values()), len(allc), '%.1f%%' % (100 * sum(yes.values()) / len(allc)),
      '| distinct codes in the four bodies', len(set(allc)), 'rows in his table', len(k84),
      '(he writes 119; the table has one row per code used)')
chars = collections.defaultdict(set)
for c, k in k84.items():
    if k['fixed_by_parallel'] == 'yes':
        chars[k['char']].add(c)
print('2184: one-to-one over the fixed values:', all(len(v) == 1 for v in chars.values()))
for c, k in k84.items():
    if k['fixed_by_parallel'] != 'yes':
        continue
    if c in main and main[c]['reading'] != k['char']:
        conflicts.append(('2184', c, k['char'], 'key.tsv ' + main[c]['reading'] + ' (' + main[c]['grade'] + ')', k['basis']))
    if c in h7150 and h7150[c] not in ('—', k['char']):
        conflicts.append(('2184', c, k['char'], 'hong7150 key ' + h7150[c], k['basis']))
k82d = {k['code']: k['char'] for k in k82}
for c, k in k84.items():
    if k['fixed_by_parallel'] == 'yes' and c in k82d and k82d[c] != k['char']:
        conflicts.append(('2184 vs 2182', c, k['char'], '2182 key ' + k82d[c], k['basis']))

with open(os.path.join(H, 'conflicts_with_main.tsv'), 'w', encoding='utf8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['issue', 'code', 'contributor_value', 'repository_value', 'contributor_basis'])
    for c in sorted(set(conflicts), key=lambda x: (x[1], x[0])):
        w.writerow(c)
print('conflicts with key.tsv or the 7150 key:', len(set(conflicts)), '(conflicts_with_main.tsv)')
