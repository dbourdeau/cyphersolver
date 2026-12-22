"""gen_places.py: list the places for the blind settler (kirchmann_fix_2026-12-20, Claude Opus 5.5, 20 Dec 2026).

Mode 'choose': every doubtful group {a|b} left in the reverted base of N1, the January files and the covering letter;
the two N1 groups the lead agent changed on 18 Dec that were not doubtful (given with both values); the checker's
three places (0087L x404 / x204; 0110R 464 / 484, twice).
Mode 'look': the groups whose one-digit check was decided by the lead agent toward the word (verdict 'misread', or
'cannot be told, counts either way'); the settler is given the place only, no options.
Writes settle/PLACES.tsv (for the settler: no key, decode, reading or clear text; anchor = clear words on the page
just before the run, as written on the page) and settle/PLACES_private.tsv (with the origin of each place; not for the settler).
Usage: python3 -I gen_places.py BASE_DIR OUT_DIR
"""
import csv, sys, re
from pathlib import Path
B, O = Path(sys.argv[1]), Path(sys.argv[2]); O.mkdir(parents=True, exist_ok=True)
N1 = '0059R 0060L 0060R 0061L 0061R 0062L 0062R'.split()
JAN = '0081L 0081R 0083R 0084L 0084R 0085L 0085R 0086L 0086R 0087L 0088R 0089L 0089R 0091R 0092L 0092R 0094L 0094R'.split()
COV = '0044R 0045L 0107R 0108L'.split()
def rows(p): return list(csv.DictReader((l for l in open(p, encoding='utf-8') if not l.startswith('#')), delimiter='\t'))
runs = {}
for p in N1 + JAN + COV + ['0110R']:
    runs[p] = {r['run_no']: (r['anchor_words'].strip(), r['numbers'].split()) for r in rows(B / f'{p}_final.tsv')}
places = []
def add(page, run, gi, opts, mode, origin):
    anchor, toks = runs[page][run]
    places.append(dict(page=page, frame=page[:4] + '.jpg', side='left' if page[4] == 'L' else 'right', run=run,
                       anchor_words=anchor, run_groups=len(toks), group_index=gi, options=opts if mode == 'choose' else '',
                       mode=mode, before=' '.join(toks[max(0, gi - 4):gi]), after=' '.join(toks[gi + 1:gi + 5]),
                       run_starts=' '.join(toks[:4]), origin=origin))
for p in N1 + JAN + COV:
    for run, (a, toks) in runs[p].items():
        for gi, t in enumerate(toks):
            if '{' in t: add(p, run, gi, t, 'choose', 'doubtful in the reverted base')
# extra choose places
def tok(p, r, g): return runs[p][r][1][g]
assert tok('0059R', '5', 10) == 'x211'; add('0059R', '5', 10, '{x211|x241}', 'choose', 'N1 lead-agent change 18 Dec (x211 -> x241)')
assert tok('0061R', '4', 16) == '68'; add('0061R', '4', 16, '{66|68}', 'choose', 'N1 lead-agent change 18 Dec (68 -> 66)')
for r, t in runs['0087L'].items():
    for gi, x in enumerate(t[1]):
        if x == 'x404': add('0087L', r, gi, '{x204|x404}', 'choose', 'checker: transcribed x404, crop shows struck 204')
for r, t in runs['0110R'].items():
    for gi, x in enumerate(t[1]):
        if x == '464': add('0110R', r, gi, '{464|484}', 'choose', 'checker: 464 or 484')
# looks
LOOKS = [('0060L', '17', 16), ('0060R', '16', 13), ('0060R', '20', 12), ('0060R', '23', 8), ('0060R', '14', 6),
         ('0081R', '1', 34), ('0089R', '4', 30), ('0081L', '3', 14), ('0085L', '1', 7), ('0086L', '3', 28),
         ('0092R', '3', 57), ('0094R', '2', 37)]
for p, r, g in LOOKS:
    t = tok(p, r, g)
    if '{' in t: print('look place already doubtful, settled in choose mode:', p, r, g, t); continue
    add(p, r, g, '', 'look', f'one-digit check decided by the lead agent (transcribed {t})')
for i, x in enumerate(places, 1): x['id'] = f'P{i:03d}'
pub = ['id', 'mode', 'page', 'frame', 'side', 'run', 'anchor_words', 'run_starts', 'run_groups', 'group_index', 'before', 'options', 'after']
with open(O / 'PLACES.tsv', 'w', encoding='utf-8') as f:
    f.write('\t'.join(pub) + '\n')
    for x in places: f.write('\t'.join(str(x[k]) for k in pub) + '\n')
with open(O / 'PLACES_private.tsv', 'w', encoding='utf-8') as f:
    f.write('\t'.join(pub + ['origin']) + '\n')
    for x in places: f.write('\t'.join(str(x[k]) for k in pub + ['origin']) + '\n')
from collections import Counter
print(len(places), Counter(x['mode'] for x in places), Counter(x['page'] for x in places))
