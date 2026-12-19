"""Compare the heights of the diamond signs in two half-size IIIF images (Pillow)."""
import csv
from pathlib import Path
import sys

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
# Half-size image, physical line, centre of diamond body in pixels.
POINTS = [
    (165, 3, 837, 591), (165, 5, 1336, 778), (165, 5, 2020, 797),
    (165, 7, 2030, 957), (165, 8, 731, 1030),
    (167, 1, 3167, 441), (167, 5, 3950, 785), (167, 8, 3030, 1078),
    (167, 9, 3902, 1168), (167, 12, 3712, 1448), (167, 12, 3821, 1448),
    (167, 14, 3266, 1630), (167, 15, 3418, 1726), (167, 24, 3531, 2552),
    (167, 26, 3051, 2730),
]


def height(tile, fraction):
    # Largest eight-connected ink component touching the central 21 x 21.
    low, high = tile.getextrema()
    threshold = high - fraction * (high - low)
    ink = {(x, y) for x in range(tile.width) for y in range(tile.height)
           if tile.getpixel((x, y)) < threshold}
    components = []
    for start in sorted(ink):
        if start not in ink or abs(start[0]-24) > 10 or abs(start[1]-64) > 10:
            continue
        stack = [start]
        ink.remove(start)
        points = []
        while stack:
            x, y = stack.pop()
            points.append(y)
            for i in range(x-1, x+2):
                for j in range(y-1, y+2):
                    if (i, j) in ink:
                        ink.remove((i, j))
                        stack.append((i, j))
        components.append((len(points), max(points)-min(points)+1))
    return max(components, default=(0, 0))[1]


def main():
    expected = []
    for view, folder in ((165, 'f158v'), (167, 'f161r'), (167, 'f161r-end')):
        with (BASE / folder / 'lines.tsv').open(encoding='utf8') as f:
            for row in csv.DictReader(f, delimiter='\t'):
                expected.extend([(view, int(row['line']))] * row['signs'].split().count('^'))
    assert expected == [(v, line) for v, line, _, _ in POINTS]
    images = {v: Image.open(path).convert('L') for v, path in zip((165, 167), sys.argv[1:], strict=True)}
    assert images[165].size == (4398, 3444) and images[167].size == (4395, 3440)
    for v, line, x, y in POINTS:
        tile = images[v].crop((x-24, y-64, x+25, y+24))
        print(v, line, x, y, *(height(tile, f) for f in (.25, .35, .45)))


if __name__ == '__main__':
    main()
