"""Decode the kemsala words of 06 Hk 3655 (and the digit groups of ../ankara3655digits) and check the tables against the readings.
usage: python decode.py          prints every row whose decoded letters differ from the reading in the table
"""
import csv, os, sys
sys.stdout.reconfigure(encoding='utf-8')
D = os.path.dirname(os.path.abspath(__file__))
PAIRS = ['كم', 'لااص', 'هل', 'در', 'سع', 'او', 'حط']      # لا (one ligature) <-> ص
KEY = {}
for a, b in ['كم', 'هل', 'در', 'سع', 'او', 'حط']:
    KEY[a], KEY[b] = b, a
ABJAD = dict(zip([*range(1, 10), *range(10, 100, 10), *range(100, 1001, 100)], 'ابجدهوزحطیكلمنسعفصقرشتثخذضظغ'))

def kemsala(s, key=KEY):
    s = s.replace('لا', '\1').replace('ص', '\2')
    return ''.join('ص' if c == '\1' else 'لا' if c == '\2' else key.get(c, c) for c in s)

def digits(s, table=ABJAD):
    return ' '.join(''.join(table[int(n)] for n in g.split() if n.isdigit()) for g in s.split('/'))

FOLD = str.maketrans({'چ': 'ج', 'پ': 'ب', 'گ': 'ك', 'ژ': 'ز', 'خ': 'ح', 'ظ': 'ض', 'ئ': 'ی'})
def fold(s):
    "Pe/che/gaf are not distinguished by the digits, nor kha from ha; spaces ignored."
    return s.translate(FOLD).replace(' ', '')

def rows(name):
    d = D + 'digits' if name == 'digits.tsv' else D          # the digit headings are a target of their own
    with open(os.path.join(d, name), encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))

if __name__ == '__main__':
    for name, dec in (('kemsala.tsv', kemsala), ('index_f0.tsv', kemsala)):
        R = [r for r in rows(name) if r['reading'] not in ('—', '?')]
        one = lambda c: digits(c) if c[0].isdigit() else dec(c)          # the index writes two words in digits
        bad = [(r, one(r['cipher'])) for r in R if r.get('heading_system') != 'clear' and fold(one(r['cipher'])) != fold(r['reading'])]
        print(f"{name}: {len(R)} readings, {len(R)-len(bad)} letter for letter")
        for r, d in bad:
            print('  ', r.get('place') or 'f. ' + r['folio'], r['cipher'], '->', d, '| read as', r['reading'])
