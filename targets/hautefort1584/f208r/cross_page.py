"""Compare 4 and + on 208r. Use Gallica view 216 at half size and Pillow."""

import csv
import sys
from pathlib import Path
from PIL import Image

# Manually placed centres in manuscript order. Each row is one cipher line.
CENTRES = [
    [(3111, 1134)],
    [(2483, 1194), (3120, 1203), (3630, 1227)],
    [(3271, 1291)],
    [(3531, 1369)],
    [],
    [(2346, 1491), (3087, 1514)],
    [(3117, 1589)],
    [(3494, 1674)],
    [(3356, 1759)],
    [(2274, 1797)],
    [(2543, 1887), (2987, 1909)],
    [(2971, 1987), (3516, 2000)],
    [(3593, 2076)],
    [(2796, 2124), (3367, 2140)],
    [(2457, 2194), (2754, 2209)],
    [(2796, 2286)],
    [(2981, 2361)],
    [],
    [(2860, 2517), (3316, 2523)],
    [(2359, 2590), (2487, 2584)],
    [],
    [(2464, 2751), (2771, 2750), (2854, 2751), (3060, 2747)],
    [(2517, 2836), (2691, 2839), (3444, 2849)],
    [(2230, 2901)],
    [(2474, 2986), (2650, 2991), (3301, 3016), (3536, 3003)],
    [(2389, 3044), (2461, 3044)],
]


def span(patch, cut):
    c = max(
        range(patch.width),
        key=lambda x: sum(patch.getpixel((x, y)) < cut for y in range(patch.height)),
    )

    def row(y):
        lo = hi = c
        while lo > 0 and patch.getpixel((lo - 1, y)) < cut:
            lo -= 1
        while hi + 1 < patch.width and patch.getpixel((hi + 1, y)) < cut:
            hi += 1
        return (c - lo, hi - c)

    return max([row(y) for y in range(15, 32) if patch.getpixel((c, y)) < cut], key=sum)


im = Image.open(sys.argv[1]).convert("L")
assert im.size == (4821, 3401)
with Path(__file__).with_name("lines.tsv").open() as f:
    lines = csv.DictReader(f, delimiter="\t")
    for line, points in zip(lines, CENTRES, strict=True):
        marks = [
            (i, s)
            for i, s in enumerate(line["signs"].split(), 1)
            if s in ("4", "+", "+e")
        ]
        for (k, s), (x, y) in zip(marks, points, strict=True):
            patch = im.crop((x - 21, y - 23, x + 21, y + 23))
            print(
                line["line"],
                k,
                s,
                x,
                y,
                *(span(patch, cut)[1] for cut in (140, 150, 160, 170)),
            )
