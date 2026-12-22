#!/usr/bin/env python3
"""Test against chance: do the words the 1921 editors print without brackets in Nos. 27 and 30 stand at the place the number gives?

    python targets/north1863/control/control.py

headwords.tsv: headwords of the 1867 printing in page order, machine-read; words are missing or misread, so an exact hit is
rarer here than on the page images. The same count is made with every page number shifted and on pages drawn at random.
"""
import csv, pathlib, random, re
H = pathlib.Path(__file__).resolve().parent
D = {int(p): w.split('|') for p, w in list(csv.reader(open(H / 'headwords.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]}
norm = lambda s: re.sub('[^a-z]', '', s.lower()).replace('our', 'or')


def same(h, w):
    """Same word, or the same stem with an ending of at most four letters."""
    h, w = norm(h), norm(w)
    if not h or not w: return False
    k = 0
    while k < min(len(h), len(w)) and h[k] == w[k]: k += 1
    return h == w or (k >= max(3, len(h) - 2) and len(w) - k <= 4)


plain = [(*map(int, r['number'].split('.')), r['edition_word']) for r in csv.DictReader(open(H.parent / 'groups.tsv', encoding='utf-8'), delimiter='\t')
         if r['letter'] in ('north_27', 'north_30') and r['edition_print'] == 'plain' and r['edition_word'].isascii()]
at = lambda p, e: D[p][e - 1] if p in D and 0 < e <= len(D[p]) else ''
print(f'{len(plain)} words printed without brackets; exact at the number as printed: {sum(same(at(p, e), w) for p, e, w in plain)}')
print('pages shifted by', ', '.join(f'{s:+d}: {sum(same(at(p + s, e), w) for p, e, w in plain)}' for s in (-10, -3, -2, -1, 1, 2, 3, 10)))
random.seed(1); L = sorted(D); r = [sum(same(at(random.choice(L), e), w) for p, e, w in plain) for _ in range(200)]
print(f'random pages, 200 rounds: mean {sum(r) / len(r):.2f}, most {max(r)}')
