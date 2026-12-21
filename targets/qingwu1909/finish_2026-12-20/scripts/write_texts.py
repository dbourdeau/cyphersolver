"""Write the texts of the five telegrams as counted in ../count.json (added 21 Dec 2026).

7142: from the hand collation (../collation_7142/collation_manual_7142.tsv), group by group, holes marked.
7151, 7146, 7147, 7152: the settled transcription decoded with K1 and K5 (counted) and K2 (shown, not counted).
Writes ../decode/T<cat>_text.tsv and prints the lines used in ../../reading.md.
Markup: plain = K1; [x] = K5 (for 7142: fixed by the Ministry's text or the taotai's); {x} = K2, probable, not counted;
one dot = one unread group. Run from anywhere: python3 -X utf8 -I write_texts.py"""
import csv, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import T, BASE, k1_frozen, _rows

K1 = {c: ch for c, (ch, g) in k1_frozen().items() if g in 'AB' and c != '1735'}
KEY = {r['code']: (r['character'], r['layer']) for r in _rows(os.path.join(T, 'key.tsv'))}
K5 = {r['code']: r['char'] for r in _rows(os.path.join(BASE, 'collation_7142', 'K5_7142_collation.tsv'))}
K2 = {r['code']: r['char'] for r in _rows(os.path.join(T, 'data', 'K2_wu_key.tsv')) if r['grade'] == 'I'}
SET = {(r['cat'], int(r['row_index'])): r['settled'] for r in _rows(os.path.join(BASE, 'settlement', 'SETTLEMENT_E.tsv'))}
COUNT = json.load(open(os.path.join(BASE, 'count.json'), encoding='utf8'))
os.makedirs(os.path.join(BASE, 'decode'), exist_ok=True)

def write(cat, rows):
    with open(os.path.join(BASE, 'decode', f'T{cat}_text.tsv'), 'w', encoding='utf8', newline='\n') as f:
        f.write('group\tcode\tcharacter\tlayer\n')
        for r in rows: f.write('\t'.join(map(str, r)) + '\n')
    n = sum(r[3] in ('K1', 'K5', 'text') for r in rows)
    assert (len(rows), n) == (COUNT[cat]['body'], COUNT[cat]['read']), (cat, len(rows), n, COUNT[cat])
    show = {'K1': '%s', 'K5': '[%s]', 'text': '[%s]', 'K2': '{%s}'}
    print(cat, f'{n}/{len(rows)}'); print(''.join(show[l] % c if l in show else '·' for _, _, c, l in rows)); print()

rows = []
for r in csv.DictReader(open(os.path.join(BASE, 'collation_7142', 'collation_manual_7142.tsv'), encoding='utf8'), delimiter='\t'):
    read = r['class'].startswith('read')
    rows.append((r['gi'], r['code'], r['clear'] if read else '', ('K1' if r['K1'] else 'text') if read else 'hole'))
write('7142', rows)
for cat in ('7151', '7146', '7147', '7152'):
    R = csv.DictReader(open(os.path.join(T, 'readings', f'T{cat}_reading.tsv'), encoding='utf8'), delimiter='\t')
    S = csv.DictReader(open(os.path.join(T, 'data', f'settled_{cat}.tsv'), encoding='utf8'), delimiter='\t')
    rows = []
    for i, (r, s) in enumerate(zip(R, S)):
        if r['layer'] == 'address': continue
        g = s['settled'] if s['status'] != 'DIFF' else SET.get((cat, i), 'open')
        layer, ch = 'hole', ''
        if s['status'] == 'DIFF' and g == 'open': g = 'unsettled'
        elif g in K1: layer, ch = 'K1', K1[g]
        elif g in K5: layer, ch = 'K5', K5[g]
        elif g in K2: layer, ch = 'K2', K2[g]
        rows.append((len(rows), g, ch, layer))
    write(cat, rows)
