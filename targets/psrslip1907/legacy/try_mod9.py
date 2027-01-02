# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
A = "абвгдежзиклмнопрстуфхцчшщыюя"
KW = "елизавета"
slip = """9/1 19/4 34/2 32/1 33/6 25/18 23/9
20/1 23/2 29/2
35/6 33/3 23/5 29/5 25/6 29/3 29/2 21/13
30/5 17/3 29/4 2/7 12/1 22/4 19/8 20/7
10/3 12/3 9/1 21/2 15/1 22/1 24/1
24/9 21/4 16/5 13/5 26/2""".split()
for mod in (9,):
    for skip in (True, False):
        toks = slip[1:] if skip else slip
        out = []
        for t in toks:
            a, b = map(int, t.split('/'))
            row = (a - 1) % mod
            i = A.index(KW[row]) + b - 1
            out.append(A[i] if i < len(A) else '?')
        print('mod', mod, 'skip', skip, ''.join(out))
        # also digits of numerator as tens/units?
        out = []
        for t in toks:
            a, b = map(int, t.split('/'))
            s = str(a)
            for ch in s:
                pass
