"""Measure the foot of each 9 and q on f. 160v lines 1–15."""
import csv
from itertools import product
from pathlib import Path
import sys

import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw

# x of stem and y near top of each head on half-size view 167.
sites = [
    [(542,590),(1415,590)],
    [(1134,690),(1371,691)],
    [(1316,788),(1769,788)],
    [(815,886),(1526,892),(1908,894),(1972,894)],
    [(1036,995),(1192,989)],
    [(1004,1098),(1778,1098)],
    [(1719,1191)],
    [(879,1305),(1348,1304)],
    [(836,1404),(1162,1402),(1928,1385)],
    [(685,1503),(963,1495),(1205,1493),(1900,1483)],
    [(629,1601),(1328,1585)],
    [(772,1695),(975,1691),(1201,1686),(1669,1677)],
    [(766,1802),(837,1799)],
    [(1188,1894),(1603,1895)],
    [(1437,1992),(1734,1991)],
]


def bend(im, cutoff):
    n, labels = cv.connectedComponents(np.uint8(np.asarray(im) < cutoff))
    hits = np.bincount(labels[14:46, 29:44].ravel(), minlength=n)
    if n == 1 or not hits[1:].max():
        return None
    y, x = np.where(labels[:74] == 1 + hits[1:].argmax())
    stem = x[(y >= 37) & (y < 47)]
    foot = x[y > y.max()-5]
    if y.max() < 54 or not stem.size:
        return None
    return np.median(stem) - np.median(foot)


def main(folder):
    im = Image.open(folder/'167.jpg').convert('L')
    with Path(__file__).with_name('lines.tsv').open() as src:
        lines = list(csv.DictReader(src, delimiter='\t'))
    sheet = Image.new('L', (1008, 1250), 255)
    draw = ImageDraw.Draw(sheet)
    cutoffs = (170, 190, 200, 205, 210)
    data = {c: {'q': [], '9': [], 'test': []} for c in cutoffs}
    k = 0
    for i, (line, pairs) in enumerate(zip(lines, sites, strict=True), 1):
        labels = [(j, s) for j, s in enumerate(line['signs'].split(), 1) if s in ('9','q')]
        for (j, s), (x, y) in zip(labels, pairs, strict=True):
            tile = im.crop((x-36,y-12,x+36,y+84))
            label = 'test' if (i, j) == (2, 16) else s
            print(f'{i}.{j}', label, *(bend(tile,c) for c in cutoffs))
            for dx, dy in product((-2, 0, 2), repeat=2):
                moved = im.crop((x-36+dx, y-12+dy, x+36+dx, y+84+dy))
                for c in cutoffs:
                    data[c][label].append(bend(moved, c))
            a,b = (k%7)*144, (k//7)*207
            sheet.paste(tile.resize((144,192)),(a,b))
            draw.text((a+10,b+192), f'{i}.{j}', fill=0)
            k += 1
    draw.text((200, 1135), 'Source gallica.bnf.fr / BnF, Français 15567, f. 160v', fill=0)
    for c, groups in data.items():
        for label, values in groups.items():
            valid = [v for v in values if v is not None]
            print(c, label, len(valid), 'of', len(values), min(valid), max(valid))
    sheet.save(folder/'dire.png')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
