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
def dec(toks, rowside, cyclic):
    out = []
    for t in toks:
        a, b = map(int, t.split('/'))
        row, off = (a, b) if rowside == 'num' else (b, a)
        row = (row - 1) % len(KW)
        base = A.index(KW[row])
        i = base + off - 1
        if i >= len(A):
            if cyclic:
                i %= len(A)
            else:
                out.append('?'); continue
        out.append(A[i])
    return ''.join(out)
for rowside in ('num', 'den'):
    for cyclic in (False, True):
        for skip in (True, False):
            toks = slip[1:] if skip else slip
            print(rowside, 'cyclic', cyclic, 'skip', skip, dec(toks, rowside, cyclic))
