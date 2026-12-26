"""Joins the two keys made side by side on the same parent: Wien 253 (key-w253.tsv) and Wien 245 (key-w245.tsv).
Usage: python3 -I -B merge_key.py key-c24f0cad17f.tsv key-w253.tsv key-w245.tsv OUT_KEY.tsv OUT_REPORT.txt
A line changed on one side only is taken from that side. Same value on both sides: the better grade, both sources.
Different values: only the decisions written below; any other difference stops the program."""
import csv, re, sys
K0, KA, KB, OUT, REP = sys.argv[1:]


def load(p):
    rows = list(csv.reader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    return rows[0], {r[0]: r for r in rows[1:]}


head, z = load(K0)
_, a = load(KA)
_, b = load(KB)
W245, W253 = 'written above the number, Wien 245 image ', 'written above the number, Wien 253 image '
# number: (value, grade, source, how it was settled)
DEC = {
    '1285': ('tir', 'A', W245 + '110, 256; with one stroke ti (effec-ti-vement, Wien 246, 056)', 'strokes'),
    '302': ('cher', 'A', W245 + '256; with one stroke che (Wien 245 image 254)', 'strokes'),
    '4212': ('il soit', 'A', W245 + '255; with two strokes soit; without strokes, for soit, on Wien 246 image 043', 'strokes'),
    '953': ('part', 'A', W245 + '255, twice; the par of image 253 stands above 953 with one stroke, missed in the first copy (953_1)', 'image'),
    '158': ('arre', 'A', W245 + '255 (arre-te, for arrêté); arrê-té on Wien 253, 082', 'spelling'),
    '3096': ('temps', 'A', W245 + '257', 'spelling'),
    '683': ('je', 'A', W245 + '110, 254, 255, 256 and ' + 'Wien 253 image 082; ie in par-t-ie', 'spelling'),
    '841': ('moi', 'A', W245 + '254, 256 and Wien 253 image 082', 'spelling'),
    'b13': ('S.M.I. (the Emperor)', 'A', W245 + '111 and Wien 253 image 071; written S. M. J.', 'spelling'),
    'b33': ('le comte de Starnberg', 'A', W245 + '111 and Wien 253 image 083; both seen again, no e after the r', 'image'),
    '1790': ('honneur (or honnê)', 'D', 'two values: honneur in the letters of Wien 253 (078, 084), honnê-t homme in those of Wien 245 (156); the same figures without strokes on 156 and 078; not settled', 'open'),
    '785': ('lut (or luy)', 'D', 'two values: ré-s-o-lut-i-on in the letters of Wien 245 (153, 155), ce que luy in Wien 246 (047); the same figures on 153 and 047; not settled', 'open'),
}
RANK = 'ABCD'
key, rep, count = {}, [], {}


def bump(k):
    count[k] = count.get(k, 0) + 1


for n in list(a) + [x for x in b if x not in a]:
    x, y, o = a.get(n), b.get(n), z.get(n)
    if x is None or y is None:
        key[n] = (x or y)[:]
        bump('only in the lot of Wien 253' if y is None else 'only in the lot of Wien 245')
        continue
    if x[1:] == y[1:]:
        key[n] = x[:]
        bump('same line on both sides')
        continue
    if x[1] == y[1]:
        bump('same value on both sides, other grade or source')
        if y == o:
            key[n] = x[:]
        elif x == o:
            key[n] = y[:]
        else:
            p, q = (x, y) if RANK.index(x[2]) <= RANK.index(y[2]) else (y, x)
            s = re.sub(r' \(before: [^)]*\)', '', q[3])
            key[n] = [n, p[1], p[2], p[3] if s in p[3] else re.sub(r'( \(before: [^)]*\))*$', '', p[3]) + '; ' + s]
        if o is None:
            rep.append(f'SAME {n} {x[1]} : Wien 253 {x[2]}, Wien 245 {y[2]} -> {key[n][2]}')
        continue
    bump('different values')
    if n in DEC:
        v, g, s, how = DEC[n]
    elif y == o:
        v, g, s, how = x[1], x[2], x[3], 'changed by the lot of Wien 253 only'
    elif x == o:
        v, g, s, how = y[1], y[2], y[3], 'changed by the lot of Wien 245 only'
    else:
        sys.exit(f'not settled: {n} {x} {y}')
    key[n] = [n, v, g, s]
    rep.append(f'DIFF {n} : Wien 253 {x[1]} ({x[2]}), Wien 245 {y[1]} ({y[2]}) -> {v} ({g}), {how}')
# the shorter forms that go with the lines above
key['1285_1'] = ['1285_1', 'ti', 'C', 'rule of the strokes; effec-ti-vement (Wien 246, 056)']
key['953_1'] = ['953_1', 'par', 'A', W245 + '253 (stroke seen again), 256']
key['1351'] = ['1351', 'vrai', 'D', b['1351'][3] + '; with two strokes ur in deser-at-ur (Wien 253, 085), which fits, u and v being one letter']
key['96_1'] = ['96_1', 'acc', 'C', 'rule of the strokes; acc-e-p-té (Wien 246, 058)']
key['532_1'] = ['532_1', 'es', 'C', 'act-es (Wien 245, 102), vacant-es (Wien 246, 043), plural both times (before: e, D)']
key['1671'] = ['1671', 'enfant', 'C', 'sense and alphabetical order, found when the lots were joined: la mort de l\'Empereur, sans enfant mâle (Wien 246, 044); between encore 1669 and ensemble 1676']
for n, v in key.items():
    assert len(v) == 4 and v[0] == n and v[2] in RANK, v

# values from the sense in one lot against words written above the number in the other
cross = {}
for name, s, t in (('sense in Wien 253, word above in Wien 245', a, b), ('sense in Wien 245, word above in Wien 253', b, a)):
    r = []
    for n in s:
        if n not in z and n in t and s[n][2] in 'CD' and t[n][2] == 'A':
            r.append((n, s[n][1], t[n][1]))
    cross[name] = r


def order(g):
    m = re.match(r'([A-Za-z]*)(\d*)(.*)', g)
    return (m[1] != '', m[1], int(m[2] or 0), m[3])


rs = [key[g] for g in sorted(key, key=order)]
open(OUT, 'w', encoding='utf-8').write('\n'.join('\t'.join(r) for r in [head] + rs) + '\n')
L = [f'key lines: parent {len(z)}, Wien 253 {len(a)}, Wien 245 {len(b)}, joined {len(key)}']
L += [f'{k}: {v}' for k, v in count.items()]
L.append('grades: ' + ', '.join(f'{g} {sum(r[2] == g for r in rs)}' for g in RANK))
L += ['', 'New numbers found on both sides, value from the sense on one side and written above the number on the other (compared after the fact, not a test under protocol):']
for k, r in cross.items():
    L.append(f'{k}: {len(r)}: ' + ', '.join(f'{n} {u}' + ('' if u == w else f' / {w}') for n, u, w in r))
two = [n for n in a if n not in z and n in b and a[n][2] in 'CD' and b[n][2] in 'CD']
L.append(f'from the sense on both sides: {len(two)}, same value {sum(a[n][1] == b[n][1] for n in two)}; other: ' + ', '.join(f'{n} {a[n][1]} / {b[n][1]}' for n in two if a[n][1] != b[n][1]))
L += ['', 'Different values:'] + [r[5:] for r in rep if r.startswith('DIFF')]
open(REP, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
