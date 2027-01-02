# -*- coding: utf-8 -*-
"""Test the slip against the candidate key pages transcribed from the scans.
Line numbering: key line a = text line (a + start - 1). Prints every decode with at most four '?'.
Usage: python test_keys.py"""
import sys, os
sys.stdout.reconfigure(encoding='utf-8')
H = os.path.dirname(os.path.abspath(__file__))
SLIP = """9/1 19/4 34/2 32/1 33/6 25/18 23/9
20/1 23/2 29/2
35/6 33/3 23/5 29/5 25/6 29/3 29/2 21/13
30/5 17/3 29/4 2/7 12/1 22/4 19/8 20/7
10/3 12/3 9/1 21/2 15/1 22/1 24/1
24/9 21/4 16/5 13/5 26/2""".split()

def load(name):
    out = []
    for l in open(os.path.join(H, name), encoding='utf-8'):
        if not l.strip() or l.startswith('#'):
            continue
        out.append(l.split(None, 1)[1].strip())
    return out

def dec(T, toks, start, swap=False):
    out = []
    for t in toks:
        a, b = map(int, t.split('/'))
        if swap:
            a, b = b, a
        idx = a + start - 2
        out.append(T[idx][b - 1] if 0 <= idx < len(T) and b <= len(T[idx]) else '?')
    return ''.join(out)

for f in ['znanie_p10.txt', 'morozov_2ed_p10.txt', 'morozov_1ed_p10.txt']:
    T = load(f)
    for skip in (True, False):
        toks = SLIP[1:] if skip else SLIP
        for swap in (False, True):
            rows = []
            for start in range(1, len(T) + 1):
                txt = dec(T, toks, start, swap)
                if txt.count('?') <= 4:
                    rows.append((start, txt))
            print('%s skip=%s swap=%s: %d full decodes' % (f, skip, swap, len(rows)))
            for start, txt in rows:
                print('   start=%2d %s' % (start, txt))
