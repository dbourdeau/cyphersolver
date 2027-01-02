# -*- coding: utf-8 -*-
"""Slip 11852 against every page that line 1 can point to (page-giver rule of 11847).

In the notebook 11847 the first row of a page is a filler of opening groups and
the last group of that row gives the page: its two halves add up to it
(98/174 = 272; 162/110 = 272; 100/172 = 272), and the text begins with the
next group.

Line 1 of this slip is 9/1 19/4 34/2 32/1 33/6 25/18 23/9.  If the filler ends
at group k, the text is the rest of the slip and the page is the sum of the
two halves of group k:
    k=1 9/1  = page 10  (Znanie XIII, Gorky, "Moi interviu")
    k=2 19/4 = page 23  (Gorky, "Prekrasnaya Frantsiya", end)
    k=3 34/2 = page 36  (Gorky, "Odin iz korolei respubliki")
    k=4 32/1 = page 33  (the same)
    k=5 33/6 = page 39  (the same)
    k=6 25/18= page 43  (the same)
    k=7 23/9 = page 32  (the same; the reading of the rule in 11847)
Two further pages were tried on the same principle and are included:
    p. 21  after 20/1 (first group of line 2, sum 21): text from group 9
    p. 216 the sum of all seven groups of line 1: text from group 8

For each page: every start of line numbering 1..len(page), line/letter and
letter/line, direct and reversed line order, letters counted from the end of
the line.  Every gap-free decode is printed.

Usage: python test_candidates.py > candidates_output.txt
"""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
H = os.path.dirname(os.path.abspath(__file__))

SLIP = """9/1 19/4 34/2 32/1 33/6 25/18 23/9
20/1 23/2 29/2
35/6 33/3 23/5 29/5 25/6 29/3 29/2 21/13
30/5 17/3 29/4 2/7 12/1 22/4 19/8 20/7
10/3 12/3 9/1 21/2 15/1 22/1 24/1
24/9 21/4 16/5 13/5 26/2""".split()
TOK = [(int(a), int(b)) for a, b in (t.split('/') for t in SLIP)]

# (number of groups before the text, page, key file, how the page is obtained)
CANDS = [
    (1, 10, 'znanie_p10_v3.txt', '9/1 = 10'),
    (2, 23, 'znanie_p23.txt', '19/4 = 23'),
    (3, 36, 'znanie_p36.txt', '34/2 = 36'),
    (4, 33, 'znanie_p33.txt', '32/1 = 33'),
    (5, 39, 'znanie_p39.txt', '33/6 = 39'),
    (6, 43, 'znanie_p43.txt', '25/18 = 43'),
    (7, 32, 'znanie_p32.txt', '23/9 = 32, last group of line 1'),
    (8, 21, 'znanie_p21.txt', '20/1 = 21, first group of line 2'),
    (7, 216, 'znanie_p216.txt', '10+23+36+33+39+43+32 = 216, sum of line 1'),
]


def load(name):
    out = []
    for l in open(os.path.join(H, name), encoding='utf-8'):
        if not l.strip() or l.startswith('#'):
            continue
        p = l.split(None, 1)
        out.append(p[1].strip() if len(p) > 1 else '')
    return out


def dec(T, toks, start, swap, rev, revorder):
    out = []
    n = len(T)
    for a, b in toks:
        if swap:
            a, b = b, a
        idx = a + start - 2
        if revorder:
            idx = n - 1 - idx
        if 0 <= idx < n:
            L = T[idx][::-1] if rev else T[idx]
            out.append(L[b - 1] if b <= len(L) else '?')
        else:
            out.append('?')
    return ''.join(out)


def main():
    print('slip: %d groups' % len(TOK))
    for k, page, fn, why in CANDS:
        T = load(fn)
        text = TOK[k:]
        rows = []
        for swap in (0, 1):
            for rev in (0, 1):
                for revorder in (0, 1):
                    for start in range(1, len(T) + 1):
                        txt = dec(T, text, start, swap, rev, revorder)
                        if '?' not in txt:
                            rows.append((swap, rev, revorder, start, txt))
        print('\n== page %d (%s), filler %d group(s), text %d groups, key %s (%d lines): '
              'gap-free decodes %d' % (page, why, k, len(text), fn, len(T), len(rows)))
        for swap, rev, revorder, start, txt in rows:
            print('   swap=%d rev=%d revord=%d start=%2d  %s'
                  % (swap, rev, revorder, start, txt))


if __name__ == '__main__':
    main()
