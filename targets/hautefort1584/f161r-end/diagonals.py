"""Compare the dark X at 161r.15.2 with all X, X° and deletion sites on the page."""
import csv
from itertools import product
from pathlib import Path
import sys

import cv2 as cv
import numpy as np
from PIL import Image, ImageDraw

# Half-size view 167. Each line lists (sign number, x, y).
CENTRES = {
    1: [(2, 2623, 433), (4, 2727, 435), (18, 3528, 432), (21, 3705, 425)],
    3: [(5, 2825, 603), (11, 3227, 605), (25, 4012, 602)],
    4: [(3, 2703, 698), (20, 3680, 690), (27, 4040, 685)],
    5: [(4, 2742, 790)],
    6: [(9, 3052, 885)],
    7: [(19, 3548, 980)],
    8: [(4, 2722, 1072)],
    10: [(15, 3380, 1255), (23, 3845, 1247)],
    11: [(6, 2867, 1348), (10, 3100, 1358)],
    13: [(12, 3095, 1523)],
    14: [(4, 2720, 1617), (12, 3160, 1620), (25, 3873, 1615)],
    15: [(2, 2612, 1715), (25, 3892, 1713)],
    16: [(7, 2873, 1812)],
    18: [(15, 3422, 1998)],
    19: [(21, 3587, 2087), (23, 3725, 2087)],
    20: [(7, 2882, 2182), (12, 3118, 2175), (30, 4010, 2160)],
    21: [(13, 3277, 2262)],
    22: [(6, 2835, 2362), (15, 3353, 2365), (16, 3428, 2368)],
    23: [(7, 2878, 2452), (16, 3375, 2457)],
    24: [(6, 2833, 2545), (10, 3020, 2545)],
    25: [(7, 2917, 2640), (18, 3433, 2633)],
    26: [(17, 3338, 2728)],
}


def inventory():
    result = {}
    for part in ("f161r", "f161r-end"):
        with (Path(__file__).resolve().parents[1] / part / "lines.tsv").open(encoding="utf8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                for k, label in enumerate(row["signs"].split(), 1):
                    if label in {"X", "X°", "DEL"}:
                        result[int(row["line"]), k] = label
    return result


def measure(tile, cutoff):
    # Smaller of the two maximum inscribed radii on each diagonal.
    y, x = np.mgrid[-34:35, -34:35]
    distance = cv.distanceTransform(np.uint8(tile < cutoff), cv.DIST_L2, cv.DIST_MASK_PRECISE)
    arms = []
    for i, j in product((-1, 1), repeat=2):
        region = (x*i >= 7) & (y*j >= 6) & (abs(x) <= 25) & (abs(y) <= 23)
        arms.append(float(distance[region].max()))
    return min(arms[0], arms[3]), min(arms[1], arms[2])


def main(scan, output):
    image = cv.imread(scan, cv.IMREAD_GRAYSCALE)
    labels = inventory()
    coords = {(n, k): (x, y) for n, row in CENTRES.items() for k, x, y in row}
    assert labels.keys() == coords.keys()
    sheet = Image.new("L", (840, 140 * ((len(coords)+6)//7)), 255)
    draw = ImageDraw.Draw(sheet)
    print("sign label cutoff falling-min falling-max rising-min rising-max")
    for i, (site, (x, y)) in enumerate(coords.items()):
        name = "%d.%d %s" % (*site, labels[site])
        a, b = i % 7 * 120, i // 7 * 140
        panel = Image.fromarray(image[y-38:y+38, x-38:x+38])
        sheet.paste(panel.resize((120, 120)), (a, b))
        draw.text((a+10, b+120), name, fill=0)
        for cutoff in (90, 120, 150, 180):
            values = [measure(image[y+j-34:y+j+35, x+h-34:x+h+35], cutoff)
                      for h, j in product((-2, 0, 2), repeat=2)]
            bounds = [f"{f(column):.1f}" for column in zip(*values) for f in (min, max)]
            print(name, cutoff, *bounds)
    sheet.save(output)


if __name__ == "__main__":
    main(*sys.argv[1:])
