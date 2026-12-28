"""Decode the three cipher lines and add up the year.
Lines A: each letter is the one before it in the row of letter-numerals (alpha, which has none before it, stays; hori is no numeral and stays).
Line B: the usual cipher, each row of nine letter-numerals reversed. The last six letters are numerals; their sum is the year."""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rows = ('ⲁⲃⲅⲇⲉⲋⲍⲏⲑ', 'ⲓⲕⲗⲙⲛⲝⲟⲡϥ', 'ⲣⲥⲧⲩⲫⲭⲯⲱⳁ')
VAL = {c: (i + 1) * 10 ** k for k, r in enumerate(rows) for i, c in enumerate(r)}
allr = ''.join(rows)
SHIFT = {a: b for a, b in zip(allr, allr[1:])}
SHIFT['ⲇ'] = 'ⲉ'; SHIFT['ⲍ'] = 'ⲏ'
REV = {a: b for r in rows for a, b in zip(r, r[::-1])}; REV.update({'H': 'ⲛ', 'E': 'ⲉ'})
n = 0
for l in open('signs.txt', encoding='utf8'):
    if l[0] == '#': continue
    out = []
    for w in l[3:].split('|'):
        s = ''
        for x in w.split():
            n += 1
            if x.endswith('?'): s += '[' + x[0] + '?]'
            elif l[0] == 'A': s += x[0] if (x[0] == 'ϩ' or (x[0] == 'ⲁ' and not (out and out[-1] and l.startswith('A2') and s == 'ⲉⲑ'))) else SHIFT[x[0]]
            else: s += REV[x[0]]
        out.append(s)
    print(l[:2], ' '.join(out))
    if l.startswith('B1'):
        y = out[-1]; v = [VAL[c] for c in y]
        am = sum(v); print('year:', ' + '.join(map(str, v)), '=', am, 'of the Martyrs; it began 29 August', am + 283, 'and 5 Paoni fell on 30 May', am + 284)
print(n, 'signs')
