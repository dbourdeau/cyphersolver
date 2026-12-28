"""Decode the cipher lines with the usual table of the Coptic scribes: the nine letters of units, tens and
hundreds are taken in reverse order. Prints each word, then reads the two damaged or open places in every way."""
import re
rows = ('ⲁⲃⲅⲇⲉⲋⲍⲏⲑ', 'ⲓⲕⲗⲙⲛⲝⲟⲡϥ', 'ⲣⲥⲧⲩⲫⲭⲯⲱⳉ')
T = {a: b for r in rows for a, b in zip(r, r[::-1])}
T.update({'N': 'ⲛ', 'E': 'ⲉ', 'ϣ': 'ϣ', 'ϩ': 'ϩ', 'ϯ': 'ϯ'})      # middle letters as strokes; three letters left plain
s = open('signs.txt', encoding='utf8').read()
s = ' | '.join(re.sub(r'^\d ', '', l) for l in s.split('\n') if l and l[0] != '#').replace('⳿', '')
s = s.replace('E ⲱ ⲱ ⳉ | ⲁ? ϥ', 'E ⲱ ⲱ ⳉ ⲁ? ϥ')
n = 0
for w in s.split(' | '):
    out = ''
    for x in w.split():
        d = x.endswith('?'); x = x[0]; n += 1
        out += T[x] + ('(?)' if d else '')
    print(f"{w:28s} {out}")
print(n, 'signs')
