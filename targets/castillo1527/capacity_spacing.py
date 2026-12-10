"""Measure inter-ink horizontal white space on Castillo 179r, in source pixels.

Run with Python 3 and Pillow: python script.py native-color.jpg printed-page.png
All x,y coordinates are zero-based from top left. Reported intervals are inclusive.
"""
import argparse
from itertools import groupby
from statistics import median

from PIL import Image


# Every two-digit transcription group on the seven consecutive lines 10 through 16.
# Each tuple gives transcription, leftmost and rightmost retained x on the native
# image. On the printed image the two x bounds are each round(0.87*x + 21).
NUMERALS = {
    10: [('18',121,144),('45',280,303),('13',322,343),('30',412,445)],
    11: [('63',87,113)],
    12: [('18',135,161),('24',162,204),('26',204,238),('99',267,293),
         ('30',295,329),('45',483,507),('26',508,536)],
    13: [('30',138,170),('86',269,313),('69',340,368),('24',443,482)],
    14: [('13',108,129),('99',163,192),('30',194,230),('26',295,334),
         ('14',335,359),('45',365,388),('15',390,407)],
    15: [('63',137,164),('86',164,199),('26',201,240),('69',251,273),('13',393,413)],
    16: [('14',112,134),('33',136,172),('13',298,319),('24',348,391),
         ('64',392,429),('15',450,469)],
}
BANDS = {
    'color': [(387,405),(409,433),(440,461),(463,488),(489,511),(514,538),(541,563)],
    'print': [(351,371),(374,393),(398,415),(420,439),(444,465),(466,488),(490,508)],
}
# Three neighbouring boundaries: phi|first mark, first mark|3, 3-with-dot|ff.
# Each entry gives a column securely in that gap. Light paper at both sides of
# a gap is counted outward until a column contains ink in the r.11 band.
ANCHORS = {'color':(317,338,365),'print':(298,316,338)}


def dark_columns(image, left, right, top, bottom, cutoff):
    pixels = image.load()
    return [any(pixels[x, y] < cutoff for y in range(top, bottom + 1))
            for x in range(left, right + 1)]


def internal_gap(image, bounds, cutoff):
    columns = dark_columns(image, *bounds, cutoff)
    first = columns.index(True)
    end = len(columns) - columns[::-1].index(True)
    return max((len(list(group)) for dark, group in groupby(columns[first:end])
                if not dark), default=0)


def boundary_gap(image, x, band, cutoff):
    columns = dark_columns(image, 0, image.width-1, *band, cutoff)
    if columns[x]:
        return 0
    left = x
    right = x
    while left and not columns[left-1]:
        left -= 1
    while right+1 < len(columns) and not columns[right+1]:
        right += 1
    return right-left+1


def measure(image, source, cutoff):
    band = BANDS[source][1]
    before, target, after = (boundary_gap(image, x, band, cutoff) for x in ANCHORS[source])
    gaps = []
    for line, boxes in NUMERALS.items():
        for numeral, left, right in boxes:
            top, bottom = BANDS[source][line-10]
            if line == 15 and numeral == '69':
                # The next row's high cross-stroke lies just under the digits.
                bottom = 534 if source == 'color' else 484
            if source == 'print':
                left, right = round(.87*left+21), round(.87*right+21)
            gaps.append(internal_gap(image, (left, right, top, bottom), cutoff))
    return (source, cutoff, before, target, after, len(gaps), median(gaps),
            max(gaps), sum(g >= target for g in gaps))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('color')
    parser.add_argument('print')
    args = parser.parse_args()
    print('source,cutoff,before,disputed,after,n_numerals,median,max,n_at_least_disputed')
    for source, size in [('color',(566,796)),('print',(537,729))]:
        with Image.open(getattr(args,source)) as opened:
            if opened.size != size:
                raise ValueError(f'{source} image must be {size}, got {opened.size}')
            image = opened.convert('L')
        for cutoff in [100,130,160,175]:
            print(*measure(image, source, cutoff), sep=',')


if __name__ == '__main__':
    main()
