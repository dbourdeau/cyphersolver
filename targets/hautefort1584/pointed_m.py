"""Compare the three pointed y forms with D, 8 and second-hand gamma."""
import csv
import gzip
from itertools import product
import json
from pathlib import Path
from statistics import median
import string
import sys

from code_context import BASE, KEYS
from m_forms import pts

# Coordinates at 50% in BnF views 164, 166 and 167.
SITES = {
    ("f158r", 25, 1): (164, 2505, 2680),
    ("f160r", 8, 3): (166, 2453, 1820),
    ("f160r", 8, 4): (166, 2515, 1816),
    ("f160r", 8, 6): (166, 2643, 1811),
    ("f161r-end", 17, 3): (167, 2671, 1906),
    ("f161r-end", 17, 8): (167, 2959, 1901),
    ("f161r-end", 17, 12): (167, 3200, 1903),
    ("f161r-end", 17, 13): (167, 3259, 1900),
    ("f161r-end", 17, 15): (167, 3372, 1910),
    ("f161r-end", 17, 17): (167, 3475, 1900),
    ("f161r-end", 17, 22): (167, 3755, 1900),
    ("f161r-end", 17, 23): (167, 3815, 1913),
    ("f161r-end", 17, 27): (167, 4011, 1899),
    ("f158r", 13, 24): (164, 3686, 1522),
}


# All D, 8 and y signs on 158r.10–14. Offsets from (2440,1140) in view 164.
TITLE = {("f158r", line, pos): (x, y) for line, row in [
    (10, [(6,366,130), (13,718,130), (23,1203,104)]),
    (11, [(3,208,229), (19,1098,198)]),
    (12, [(4,251,323), (14,816,305)]),
    (13, [(10,534,404), (15,781,390), (19,995,382), (20,1043,382),
          (24,1246,382), (30,1553,348)]),
    (14, [(1,79,502), (6,330,503), (23,1335,460), (26,1496,455)]),
] for pos, x, y in row}


def audit():
    lines = {}
    for path in sorted(BASE.glob("f*/lines.tsv")):
        with path.open(encoding="utf8") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                lines[path.parent.name, int(row["line"])] = row["signs"].split()
    signs = {(p, n, i): s for (p, n), seq in lines.items()
             for i, s in enumerate(seq, 1)}
    assert {loc for loc, s in signs.items() if loc[0].startswith("f1") and
            (s == "y" or (loc[:2] in {("f160r", 8), ("f161r-end", 17)}
                          and s in {"8", "D"}))} == SITES.keys()
    controls = [loc for loc, s in signs.items()
                if loc[0] == "f208v" and 4 <= loc[1] <= 9 and s in {"gamma", "D", "8"}]
    sites = dict(SITES)
    for loc, xy in zip(controls, pts, strict=True):
        sites[loc] = (217, *xy)
    key = KEYS[0]
    assert key["y"] == "?"
    def decode(seq):
        return "".join(key[s] for s in seq)
    folio = "f161r-end"
    row = lines[folio, 17]
    frames = [decode(lines["f160r", 8][2:7]), decode(row[11:20]),
              decode(row[22:] + lines[folio, 18][:2])]
    assert frames == ["mes?e", "mes?ement", "?arseile"]
    assert row[-2:] + lines[folio, 18][:2] == lines[folio, 20][19:23] == "8 H k Q".split()
    assert decode(lines[folio, 20][16:27]) == "pareilement"
    with gzip.open(BASE.parents[1] / "lang/lexicons/fr.json.gz") as f:
        words = json.load(f)
    for pattern in frames + ["?arseille"]:
        print(pattern, [pattern.replace("?", c) for c in string.ascii_lowercase
                        if pattern.replace("?", c) in words])
    local = {loc for loc, sign in signs.items() if loc[0] == "f158r"
             and 10 <= loc[1] <= 14 and sign in {"D", "8", "y"}}
    assert local == set(TITLE)
    assert lines["f158r", 13][23:] == "y P L 15 17 9 8".split()
    assert lines["f158r", 3][15:25] == "D P L S & Q X O 9 8".split()
    return [(loc, signs[loc], point) for loc, point in sites.items()]


def compare(folder, sites):
    import cv2
    import numpy as np
    from PIL import Image, ImageDraw
    pages = {v: np.asarray(Image.open(folder / f"{v}.jpg").convert("L"))
             for v in (164, 166, 167, 217)}
    sheet = Image.new("L", (800, 640), 255)
    draw = ImageDraw.Draw(sheet)
    for k, ((folio, line, pos), sign, (v, x, y)) in enumerate(sites):
        page = pages[v]
        values = []
        for i, j, t in product(range(-2, 3), range(-2, 3), (70, 90, 110)):
            patch = page[y+j-27:y+j+8, x+i+9:x+i+37]
            stats = cv2.connectedComponentsWithStats((patch < t).astype("uint8"), connectivity=8)[2]
            values.append(max([int(n) for a, b, w, h, n in stats[1:]
                               if a and b and a+w < 28 and b+h < 35] or [0]))
        label = f"{folio[1:5]}.{line}.{pos} {sign}"
        print(label, min(values), median(values), max(values))
        a, b = 100*(k % 8), 128*(k // 8)
        tile = Image.fromarray(page[y-36:y+44, x-40:x+40])
        sheet.paste(tile, (a, b))
        draw.text((a, b+84), label, fill=0)
        draw.text((a, b+103), f"{min(values)}..{max(values)}", fill=0)
    sheet.save(folder / "pointed-m.png")

    # Preserve the faint strokes for visual comparison without thresholding.
    detail = [(loc, (164, x+2440, y+1140)) for loc, (x,y) in TITLE.items()]
    detail.extend((loc, point) for loc, sign, point in sites
                  if sign == "y" and loc[0] != "f158r")
    chart = Image.new("L", (800, 680), 255)
    draw = ImageDraw.Draw(chart)
    for k, ((_, line, pos), (view, x, y)) in enumerate(detail):
        a, b = 160*(k % 5), 170*(k // 5)
        tile = Image.fromarray(pages[view][y-35:y+35, x-35:x+35])
        chart.paste(tile.resize((150,150)), (a,b))
        draw.text((a+8,b+150), f"view {view}, {line}.{pos}", fill=0)
    chart.save(folder / "montpensier.png")


if __name__ == "__main__":
    sites = audit()
    if len(sys.argv) > 1:
        compare(Path(sys.argv[1]), sites)
