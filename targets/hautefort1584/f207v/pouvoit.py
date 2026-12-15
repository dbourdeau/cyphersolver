"""Measure the signs shaped like z or 3 on lines 14–16 of BnF view 216."""
import csv
from pathlib import Path
import sys

from PIL import Image

# Centres on the 4821 by 3401 half-size view, 207v on left.
sites = [(924, 2118), (1106, 2119), (1960, 2117), (1436, 2217),
         (876, 2284), (1296, 2294), (1500, 2300)]
loops = [(1496, 1133), (1909, 1226), (1865, 1921), (1547, 2021), (1215, 2287)]


def height(im, x, y, threshold):
    patch = im.crop((x - 9, y - 24, x + 9, y + 24))
    box = patch.point(lambda grey: 255 if grey < threshold else 0).getbbox()
    return box[3] - box[1]


def main(path, output):
    with Path(__file__).with_name("lines.tsv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    labels = [(row["line"], i, s) for row in rows[13:16]
              for i, s in enumerate(row["signs"].split(), 1)
              if s in ("3", "z", "z-or-3")]
    assert len(labels) == len(sites)
    im = Image.open(path).convert("L")
    print(im.size)
    for label, (x, y) in zip(labels, sites):
        values = [height(im, x + dx, y, t) for dx in range(-2, 3)
                  for t in (120, 140, 160, 180, 200)]
        print(*label, min(values), max(values))
    if output:
        sheet = Image.new("L", (7*150, 320), 255)
        for row, points in enumerate((sites, loops)):
            for i, (x, y) in enumerate(points):
                tile = im.crop((x-23, y-25, x+23, y+25))
                sheet.paste(tile.resize((138, 150)), (150*i, 160*row))
        sheet.save(output)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
