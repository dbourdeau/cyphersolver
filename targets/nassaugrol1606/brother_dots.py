"""Compare B03 dot sites chosen on S 995 frame 4 with frame 3. Requires Pillow."""

import sys
from pathlib import Path
from statistics import median

from PIL import Image

# Native frame 4 coordinates. Walk clockwise from the upper left.
SITES = [
    ("NW", 1835, 823), ("N", 1839, 820), ("NE", 1845, 819),
    ("E", 1848, 824), ("SE", 1846, 829), ("S", 1840, 830),
    ("SW", 1837, 829), ("W", 1833, 827), ("center", 1841, 825),
]


def contrast(im, x, y):
    # Compare the darkest pixel in a 3x3 patch with its immediate surround.
    patch, border = [], []
    for dx in range(-2, 3):
        for dy in range(-2, 3):
            region = border if max(abs(dx), abs(dy)) == 2 else patch
            region.append(im.getpixel((x + dx, y + dy)))
    return median(border) - min(patch)


def main(folder):
    frames = [Image.open(folder / f"{n:05}.jpg").convert("L") for n in (4, 3)]
    assert all(im.size == (2500, 1966) for im in frames)
    print("site    frame4 frame3(-1,-11) frame3(0,-11)")
    for site, x, y in SITES:
        a = contrast(frames[0], x, y)
        b, c = (contrast(frames[1], x + dx, y - 11) for dx in (-1, 0))
        print(f"{site:6} {a:6.1f} {b:14.1f} {c:13.1f}")


    # Gap between dots and numeral. Widen by one pixel left and two right.
    for lo, hi in [(1852, 1857), (1851, 1859)]:
        for im, dx, dy in [(frames[0], 0, 0), (frames[1], -1, -11), (frames[1], 0, -11)]:
            values = [contrast(im, x + dx, y + dy)
                      for x in range(lo, hi + 1) for y in range(819, 831)]
            print(lo, hi, dx, dy, "median", median(values), "max", max(values))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
