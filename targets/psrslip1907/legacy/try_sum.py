# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
slip = """9/1 19/4 34/2 32/1 33/6 25/18 23/9
20/1 23/2 29/2
35/6 33/3 23/5 29/5 25/6 29/3 29/2 21/13
30/5 17/3 29/4 2/7 12/1 22/4 19/8 20/7
10/3 12/3 9/1 21/2 15/1 22/1 24/1
24/9 21/4 16/5 13/5 26/2""".split()
alphs = {
 '34': "абвгдежзиійклмнопрстуфхцчшщъыьѣэюя",
 '35': "абвгдежзиійклмнопрстуфхцчшщъыьѣэюяѳ",
 '36': "абвгдежзиійклмнопрстуфхцчшщъыьѣэюяѳѵ",
 '33': "абвгдежзиіклмнопрстуфхцчшщъыьѣэюя",
 '37': "абвгдеёжзиійклмнопрстуфхцчшщъыьѣэюяѳ",
}
def dec(A, toks, mode, swap=False):
    out = []
    for t in toks:
        a, b = map(int, t.split('/'))
        if swap: a, b = b, a
        i = (a + b - 1) if mode == 'sum' else (a - b) if mode == 'diff' else (a * b)
        i = i % len(A) if 'cyc' in mode else i
        out.append(A[i-1] if 1 <= i <= len(A) else '?')
    return ''.join(out)
for name, A in alphs.items():
    for mode in ('sum', 'sumcyc', 'diff', 'diffcyc'):
        for skip in (True, False):
            toks = slip[1:] if skip else slip
            print(name, mode, 'skip', skip, dec(A, toks, mode))
