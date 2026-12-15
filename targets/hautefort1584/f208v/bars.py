"""Compare the low bar of OVER against all 4, Q and + signs in 208v.15–19."""
import csv
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

# Centres of the stems at the horizontal stroke, relative to (575, 1950).
BARS = {
    15: [(458, 218), (552, 195), (762, 216), (1059, 199), (1116, 193), (1206, 218)],
    16: [(149, 282), (335, 303), (1200, 310)],
    17: [(408, 385), (853, 389), (1148, 385)],
    18: [(143, 450), (1136, 459)],
    19: [(182, 550), (498, 531), (790, 559), (1116, 561)],
}

# Reference y of the short signs on each side, in the same crop.
REF = {
    15: [(370, 180), (580, 185), (712, 194), (1000, 183), (1165, 197), (1253, 186)],
    16: [(92, 266), (288, 279), (382, 275), (1158, 276), (1340, 279)],
    17: [(372, 357), (454, 353), (799, 356), (915, 358), (1097, 358), (1200, 363)],
    18: [(77, 434), (239, 440), (1070, 449), (1290, 451)],
    19: [(130, 513), (235, 519), (438, 523), (548, 527), (750, 536), (832, 532), (1019, 542), (1224, 530)],
}



def measure(tile, y):
    """Median row of maximum ink within five rows of the marked bar."""
    rows = np.arange(y - 5, y + 6)
    strip = np.asarray(tile)[rows, 10:50]
    for cutoff in (140, 165, 190):
        ink = (strip < cutoff).sum(axis=1)
        yield int(np.median(rows[ink == max(ink)])) - 44


def main(scan, output):
    page = Image.open(scan).convert("L")
    if page.size == (4822, 3403):
        page = page.crop((575, 1950, 2075, 2590))
    assert page.size == (1500, 640)
    sheet = Image.new("RGB", (720, 320), "white")
    draw = ImageDraw.Draw(sheet)
    with Path(__file__).with_name("lines.tsv").open() as src:
        lines = {int(r["line"]): r["signs"].split() for r in csv.DictReader(src, delimiter="\t")}
    j = 0
    for n, pts in BARS.items():
        sites = [(k, s) for k, s in enumerate(lines[n], 1) if s in ("Q", "4", "+", "OVER")]
        for (k, sign), (x, y) in zip(sites, pts, strict=True):
            ref = round(np.interp(x, *zip(*REF[n])))
            tile = page.crop((x - 30, ref - 44, x + 30, ref + 68))
            offsets = list(measure(tile, y - ref + 44))
            print(n, k, sign, *offsets)
            a, b = j % 9 * 80, j // 9 * 160
            sheet.paste(tile, (a, b))
            draw.line((a, b + 44, a + 7, b + 44), fill="blue")
            draw.text((a, b + 114), f"{n}.{k} {sign}", fill="black")
            draw.text((a, b + 130), str(offsets), fill="black")
            j += 1
    sheet.save(output)


if __name__ == "__main__":
    main(*sys.argv[1:])
