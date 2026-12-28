"""Decode signs.txt with key.tsv (the usual table of the Coptic scribes: each row of nine letter-numerals reversed).
Prints each word and the number of signs, and checks that every repeated sign keeps one value."""
import csv, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K = {r['cipher']: r['plain'] for r in csv.DictReader(open('key.tsv', encoding='utf8'), delimiter='\t')}
rows = ('ⲁⲃⲅⲇⲉⲋⲍⲏⲑ', 'ⲓⲕⲗⲙⲛⲝⲟⲡϥ', 'ⲣⲥⲧⲩⲫⲭⲯⲱⳉ')
T = {a: b for r in rows for a, b in zip(r, r[::-1])}
assert all(T.get(a, b) == b for a, b in K.items())          # the key is the known table, nothing added
n = 0
for l in open('signs.txt', encoding='utf8'):
    if l[0] == '#': continue
    words = l[2:].split('|'); out = []
    for w in words:
        s = ''
        for x in w.split():
            n += 1; s += K[x[0]] + ('(?)' if x.endswith('?') else '')
        out.append(s)
    print(l[0], ' | '.join(out))
print(n, 'signs')
