"""Write key_hong7150.tsv: the 洪 book values recovered from catalogue 7150 and its print (frozen key H1, the four
H1r codes, and the corrections found after the tests of 9 Dec 2026), with the source of every value and its
relation to the upstream key of this target (../key.tsv). Run from targets/qing1909t331/hong7150/.
Nothing here changes ../key.tsv: where the two keys differ, both values are listed for the maintainers' decision."""
import csv, json, os

H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda *p: os.path.join(H, *p)
VARIANTS = {frozenset('煙烟'), frozenset('非啡')}


def h1(path):
    K = {}
    for l in open(path, encoding='utf8'):
        if l.startswith('#') or l.startswith('char\t'): continue
        f = l.rstrip('\n').split('\t'); K[f[1]] = (f[0], f[2], f[3])
    return K


H1 = h1(J('frozen', 'H1_hong_key.tsv')); H1r = h1(J('data', 'H1r_hong_key.tsv'))
ev = {}
for l in open(J('tests_2026-12-09', 'inputs', 'key_qinghong1909.tsv'), encoding='utf8'):
    if l.startswith('#') or l.startswith('code\t'): continue
    f = l.rstrip('\n').split('\t'); ev[f[0]] = (f[2], f[3])
UP = {r['code']: (r['reading'], r['grade']) for r in csv.DictReader(open(J('..', 'key.tsv'), encoding='utf8'), delimiter='\t')}
COR = {}
for l in open(J('data', 'corrections_after_test.tsv'), encoding='utf8'):
    if l.startswith('#') or l.startswith('code\t'): continue
    f = l.rstrip('\n').split('\t'); COR[f[0]] = (f[1], f[2], f[3], f[4])
places = {}
for r in csv.DictReader(open(J('data', 'H_align_7150.tsv'), encoding='utf8'), delimiter='\t'):
    if r['reading'] and r['char']:
        places.setdefault(r['reading'], []).append(f"{r['part']}/{r['page']} r{r['row']} c{r['col']} {r['char']}")
t2 = json.load(open(J('tests_2026-12-09', 'results', 't2_order.json'), encoding='utf8'))
oop = {o['code'] for o in t2['out_of_place_H1']}

rows = []
codes = sorted(set(H1) | {c for c in ev if ev[c][0].startswith('H1r')} | set(COR))
for c in codes:
    if c in H1:
        ch, gr, occ = H1[c]; layer = f'H1-{gr} (frozen)'
    elif c in ev:
        ch = H1r[c][0] if c in H1r else ''; layer = 'H1r (rebuilt, not tested)'
    else:
        ch, layer = '', 'after test (not tested)'
    src = '; '.join(places.get(c, [])) or ('settled transcription of 7150, see data/corrections_after_test.tsv' if c in COR else '')
    check = ev.get(c, ('', ''))[1]
    up = UP.get(c)
    if not up or not ch: cmp = '' if not up else 'upstream only here'
    elif up[0] == ch: cmp = 'same'
    elif frozenset((up[0], ch)) in VARIANTS: cmp = 'same word (variant character)'
    else: cmp = 'differs'
    after = COR[c][1] if c in COR else ''
    rows.append([c, ch or '—', layer, src, check, f'{up[0]} ({up[1]})' if up else '', cmp,
                 'out of place' if c in oop else '', after, COR[c][3] if c in COR else ''])
with open(J('key_hong7150.tsv'), 'w', encoding='utf8', newline='\n') as f:
    f.write('# The 洪 (Hong) book of 1902, partial: values recovered from catalogue 7150 (Sheng Xuanhuai, 27-28 Jan 1909) aligned with its print in 愚齋存稿 卷23 附 電奏補遺 (1939). Andrew Beling, with AI agents, 9 Dec 2026. See README.md.\n')
    f.write('# character: the frozen H1 value (frozen/H1_hong_key.tsv), or the H1r value (data/H1r_hong_key.tsv). source_7150: every place the round-2 alignment gave this code, with the printed character there.\n')
    f.write('# upstream: the value and grade in ../key.tsv (C fixed by a parallel text, P probable, U open), for comparison only. order: "out of place" when both code neighbours in H1 share a radical this character lacks (tests_2026-12-09/results/t2_order.json).\n')
    f.write('# after_test: the value proposed after the tests by a one-for-one re-alignment (data/corrections_after_test.tsv); not tested. "open" and "withdrawn" mean H1\'s value should not be used.\n')
    f.write('code\tcharacter\tlayer\tsource_7150\tcheck\tupstream\tcompare\torder\tafter_test\tafter_test_basis\n')
    for r in rows: f.write('\t'.join(r) + '\n')
print(len(rows), 'rows;', sum(r[6] == 'same' for r in rows), 'same,', sum(r[6].startswith('same word') for r in rows), 'variant,',
      sum(r[6] == 'differs' for r in rows), 'differ;', sum(bool(r[8]) for r in rows), 'with an after-test value')
