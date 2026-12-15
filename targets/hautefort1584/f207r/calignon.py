"""Compare the delta after Calignon with all the other deltas on 207r.1–8."""
from collections import Counter
import csv
from itertools import product
import json
from pathlib import Path
import sys

import cv2 as cv
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
# Half-size view 215, relative to (2900, 1050). Each row is one line.
CENTRES = [
    [(933,46)],
    [(468,125),(654,120),(912,115)],
    [(538,200),(980,178),(1181,173),(1339,169)],
    [(473,263),(860,253),(1060,246),(1252,230)],
    [(280,345),(515,342),(1379,301)],
    [(775,400),(892,395),(1129,382),(1367,369)],
    [(655,478),(1113,466),(1248,453)],
    [(555,548),(850,541),(1040,531),(1082,532)],
]


def inventory():
    with (HERE / "lines.tsv").open(encoding="utf8") as f:
        lines = [row["signs"].split() for row in csv.DictReader(f, delimiter="\t")]
    key = json.loads((HERE.parent / "key_hand2.json").read_text())
    assert "".join(key[s] for s in lines[6][22:]) == "madepuis"
    for line, coords in enumerate(CENTRES, 1):
        signs = [(k, s) for k, s in enumerate(lines[line-1], 1) if s in ("8", "gamma", "D")]
        for (k, s), (x, y) in zip(signs, coords, strict=True):
            yield (line, k), s, x+2900, y+1050


def compare(scan, output):
    image = cv.imread(scan, cv.IMREAD_GRAYSCALE)
    sheet = Image.new("L", (750, 900), 255)
    draw = ImageDraw.Draw(sheet)
    centres = {}
    for i, (site, label, x, y) in enumerate(inventory()):
        centres[site] = x, y
        a, b = i % 5 * 150, i // 5 * 150
        tile = Image.fromarray(image[y-30:y+30, x-30:x+30])
        sheet.paste(tile.resize((128,128)), (a,b))
        draw.text((a+5,b+129), "%d.%d %s" % (*site, label), fill=0)
    sheet.save(output)
    for source in [(7,23), (8,24)]:
        x, y = centres[source]
        wins = Counter()
        for w, i, j in product((15,17,19), (-2,0,2), (-2,0,2)):
            h = w+2
            template = image[y+i-h:y+i+h, x+j-w:x+j+w+1]
            scores = {}
            for site, (u,v) in centres.items():
                if site != source:
                    search = image[v-30:v+30, u-30:u+30]
                    scores[site] = cv.matchTemplate(search, template, cv.TM_CCOEFF_NORMED).max()
            wins[max(scores, key=scores.get)] += 1
        print(source, wins)


if __name__ == "__main__":
    compare(*sys.argv[1:])
