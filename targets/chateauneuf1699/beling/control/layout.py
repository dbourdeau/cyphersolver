"""How the code table was laid out, shown with values from outside the 1693 letters only (basis 1690 or 1699 in key.tsv).

Single letters: a b c d ... z stand two by two from 2 and 3 upwards. Syllables: a consonant with a e i o u goes up by ten.
The row for m starts at 86 with me; ma stands outside it, at 355. The published value 244 = app is left out: see key.tsv.
Prints how many outside values stand in their place, every exception, and what the layout gives for the cells without one."""
import csv, pathlib
K = {int(r['group']): r for r in csv.DictReader(open(pathlib.Path(__file__).resolve().parent.parent / 'key.tsv', encoding='utf-8'), delimiter='\t')}
OUT = {n: r['value'] for n, r in K.items() if r['basis'] in ('1690', '1699') and r['value']}
ROWS = {'b': 191, 'c': 301, 'd': 192, 'f': 213, 'g': 104, 'h': 224, 'l': 185, 'n': 246, 'p': 167, 'qu': 327, 'r': 88, 's': 188, 't': 278, 'v': 89, 'j': 314}


def test(name, cells):
    good = [n for n, v in cells if OUT.get(n) == v]; wrong = [(n, OUT[n], v) for n, v in cells if n in OUT and OUT[n] != v]
    print(f'{name}: {len(good)} outside values in place, {len(wrong)} not', wrong or '')
    for n, v in cells:
        if n in K and n not in OUT: print(f'  {n}: the layout gives {v}; key.tsv has {K[n]["value"]} ({K[n]["basis"]})')


test('single letters', [(3 * i + j, x) for i, x in enumerate('abcdefghiklmnopqrstuxyz') for j in (2, 3)])
test('syllables', [(a + 10 * i, c + v) for c, a in ROWS.items() for i, v in enumerate('aeiou')] + [(86 + 10 * i, 'm' + v) for i, v in enumerate('eiou')])
