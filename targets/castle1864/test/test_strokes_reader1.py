"""T1-T3 of TEST_PLAN.md. Alphabets typed from the page images of Myer 1868, pp. 68 and 107."""
import itertools
FOUR = {'11':'A','1423':'B','234':'C','111':'D','23':'E','1114':'F','1142':'G','231':'H','2':'I',
        '2231':'J','1434':'K','114':'L','2314':'M','22':'N','14':'O','2343':'P','2342':'Q','142':'R',
        '143':'S','1':'T','223':'U','2311':'V','2234':'W','1431':'X','222':'Y','1111':'Z',
        '2222':'&','1143':'ing','2223':'tion'}
TWO = {'22':'A','2112':'B','121':'C','222':'D','12':'E','2221':'F','2211':'G','122':'H','1':'I',
       '1122':'J','2121':'K','221':'L','1221':'M','11':'N','21':'O','1212':'P','1211':'Q','211':'R',
       '212':'S','2':'T','112':'U','1222':'V','1121':'W','2122':'X','111':'Y','2222':'Z','1111':'&',
       '2212':'ing','1112':'tion'}
def look(table, groups):
    return [table.get(g, '?') for g in groups]
# T1: 1865 digit passages as transcribed (see transcription.tsv)
p366 = [['2314','11','1','1','2','23','2343','142','14','2314'],
        ['2','143','23','111','|5|','1','14','|5|','1423','|5|'],
        ['2314','222','|5|','2234','2','1114','23','|555|']]
p369 = [['1423','11','234','234','14','|555|']]
for name, lines in (('p366', p366), ('p369', p369)):
    for tname, t in (('four', FOUR), ('two', TWO)):
        out = ' / '.join(''.join(t.get(g, g if g.startswith('|') else '?') for g in ln) for ln in lines)
        print(f'T1/T2 {name} {tname}: {out}')
# T3: 1864 strokes, p223 lines 1-2 (V = vertical |, R = /, L = \)
base = [['R','L','L','R'], ['V','V'], ['V','L','R'], ['L'], '5',
        ['V','V','R'], ['R'], ['R','L','R','R'], ['R','R','L'], ['L','R'], ['L','R','R'], ['L','R','L'], '555']
# doubtful strokes: (group index, stroke index, alternative)
doubts = [(0,1,'V'), (2,0,'L'), (3,None,['L','R']), (10,None,['L','R'])]
variants = []
for mask in itertools.product([0,1], repeat=len(doubts)):
    g = [list(x) if isinstance(x, list) else x for x in base]
    for on, (gi, si, alt) in zip(mask, doubts):
        if on:
            if si is None: g[gi] = list(alt)
            else: g[gi][si] = alt
    variants.append((mask, g))
results = []
for tname, table, digits in (('four', FOUR, '1234'), ('two', TWO, '12')):
    for assign in itertools.product(digits, repeat=3):
        m = dict(zip('VRL', assign))
        for mask, g in variants:
            groups = [''.join(m[s] for s in x) for x in g if isinstance(x, list)]
            dec = [table.get(x, '?') for x in groups]
            score = sum(d != '?' for d in dec)
            text = ''; k = 0
            for x in g:
                if isinstance(x, list): text += dec[k]; k += 1
                else: text += ' ' + x + ' '
            results.append((score, tname, ''.join(assign), mask, text))
results.sort(key=lambda r: -r[0])
print('T3 groups per variant:', sum(isinstance(x, list) for x in base))
for r in results[:25]:
    print('T3', r[0], r[1], 'V/R/L=' + r[2], 'doubt-mask', r[3], r[4])
print('T3 perfect readings:', sum(1 for r in results if r[0] == 11))
print('--- T3 restricted to assignments where the three shapes get different digits (four) or where | is merged with \\ or / (two-shape reading)')
inj = [r for r in results if r[1] == 'four' and len(set(r[2])) == 3]
inj.sort(key=lambda r: -r[0])
for r in inj[:12]:
    print('T3inj', r[0], r[1], 'V/R/L=' + r[2], r[3], r[4])
two_shape = [r for r in results if r[2][1] != r[2][2] and r[2][0] in (r[2][1], r[2][2])]
two_shape.sort(key=lambda r: -r[0])
for r in two_shape[:16]:
    print('T3two-shape', r[0], r[1], 'V/R/L=' + r[2], r[3], r[4])
print('--- English check of T3 with / = 1 and both \\ and | = 2 (assignment V/R/L = 212), two-element code')
for r in results:
    if r[1] == 'two' and r[2] == '212' and r[3] in ((0,0,0,0),(0,0,1,1)):
        print('T3 reading / = 1, \\ and | = 2:', r[3], r[4])
