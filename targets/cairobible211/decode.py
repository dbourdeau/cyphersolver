"""Usual Coptic numeral cipher: in each row of nine numeral letters the order is reversed. Strokes (⳾) = ⲛ."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K = {}
for row in ('ⲁⲃⲅⲇⲉⲋⲍⲏⲑ', 'ⲓⲕⲗⲙⲛⲝⲟⲡϥ', 'ⲣⲥⲧⲩⲫⲭⲯⲱ'):
    if len(row) == 9: K.update(zip(row, reversed(row)))
K['⳾'] = 'ⲛ'
s = open('signs_only.txt', encoding='utf8').read().split()
print(' '.join(x if x == 'ⲫϯ' else K[x] for x in s))
