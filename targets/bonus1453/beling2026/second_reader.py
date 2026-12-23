"""The second reader's blind copy and x-sign calls against Jakub Frackiewicz's sign lists.
usage: python3 second_reader.py >> results.txt"""
import collections, difflib, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); HIS = os.path.join(HERE, '..', 'outside_KubaFracek_2026-12-16')
# shape label -> his sign, by the descriptions in his key.tsv
M = {'STEM_2BARS': '=|', 'O_DOT': 'O', 'THETA': '(.)', 'STEM_MIDBAR': '|-', 'SIGMA_FLAG': '8-', 'SIGMA_FLAG_BAR': '8-', 'CC_SLASH': 'ccs',
     'V_DOT': 'v.', 'TWO': '2', 'NINE': 'q', 'LOLLIPOP': 'q', 'B_LOOP': 'b', 'T_CROSS_DOTS': '.+.', 'F_HIGH': '|=', 'H_CURL': 'H',
     'H_2BARS': 'H', 'CHE_4OPEN': 'h', 'X_TAIL': 'x', 'X_TAILBLOB': 'x', 'X_NOTAIL': 'r', 'BAR_O': '-o', 'RHO': 'p', 'CAP_BARS': 'TIB',
     'G_SLASH': 'gs', 'DELTA_2BARS': 'd#', 'DELTA_1BAR': "d'", 'TWO_STEM': '2/', 'TWO_STEM_RING': 'zs', 'C1_SLASH': 'cs', 'FOUR_OPEN': '4',
     'CARET': 'V^', 'R_SMALL': 'R', 'QQ': 'qq', 'FF_B': 'sp', 'P_BAR': 'p_', 'GAMMA_CORNER': 'G', 'O_BAR_RIGHT': 'o-', 'LOOP_V_LOOP': 'CHE',
     'F_H': 'hh', 'QN': 'qn', 'O_BAR_O': 'oo', 'THREE': '3', 'ONE': '1', 'INV_T': '_|_', 'EIGHT': '8', 'EX': 'ex', 'F_PLAIN': 'F', 'SIX': '6', 'R_FLAG': 'r'}
his = {}
for rec in ('R5516', 'R5519', 'R5522'):
    for l in open(os.path.join(HIS, f'signs_{rec.lower()}.txt'), encoding='utf-8'):
        if re.match(r'\d\d ', l): his[rec, l[:2]] = re.sub(r'\{.*?\}|\[.*?\]', '', l[3:]).split()
total = same = 0; diff = []
for l in open(os.path.join(HERE, 'blind_copy.txt'), encoding='utf-8'):
    if l[0] == '#': continue
    strip, text = l.split(':', 1); rec = {'N': 'R5516', 'L': 'R5519', 'M': 'R5522'}[strip[0]]
    text = re.sub(r'<clear>.*?</clear>|\(cut\)|\[blot\]', '', text).replace('{C_SMALL} {X_TAILBLOB}', 'EX')
    labels = [t.split('|')[0].strip('{}?') for t in text.split() if t not in '|.']; signs = [M[t] for t in labels]
    match = lambda h: difflib.SequenceMatcher(None, signs, h, autojunk=False)
    row, h = max(((k[1], h) for k, h in his.items() if k[0] == rec), key=lambda t: sum(b.size for b in match(t[1]).get_matching_blocks()))
    b = max(match(h).get_matching_blocks(), key=lambda b: b.size)
    h = h[max(0, b.b - b.a - 2):b.b - b.a + len(signs) + 2]; m = match(h)          # the part of his row that the strip shows
    total += len(signs); same += sum(b.size for b in m.get_matching_blocks())
    diff += [f'{rec} row {row} copy {" ".join(signs[i:j])}, his {" ".join(h[p:q])}' for op, i, j, p, q in m.get_opcodes() if op != 'equal' and i != j]
print(f'\nSecond reader, blind copy: {same} of {total} signs are his ({same / total:.1%}); different: ' + '; '.join(diff))
calls = collections.defaultdict(list)
for l in open(os.path.join(HERE, 'x_signs.tsv'), encoding='utf-8'):
    if l[0] == 'R': r = l.split('\t'); calls[r[0], r[1]].append(r[5].strip()[0])
tab = collections.Counter()
for k, mine in calls.items():
    theirs = [{'x': 'a', 'X': 'f'}[s.rstrip('?')] for s in his[k] if s.rstrip('?') in ('x', 'X')]
    assert len(theirs) == len(mine), k
    tab.update(zip(theirs, mine))
print(f'Second reader, x-signs in {len(calls)} rows (his value, call): ' + ', '.join(f'{h}/{m} {n}' for (h, m), n in sorted(tab.items())))
