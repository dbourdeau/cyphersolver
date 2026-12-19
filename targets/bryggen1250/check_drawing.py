"""Recount preselected areas of Nordby's *drawing*, not the wood.

Requires pdfimages (Poppler) and Pillow. No image is stored or distributed.
Coordinates in the native images start at (0,0) top left. Right/bottom excluded.
The strips were chosen after looking at the drawing. This is a repeatable check
of a transcription, not automatic segmentation or independent evidence.
"""
from hashlib import sha256
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

from PIL import Image
from replay import groups, pair

PDF_SHA256 = "bdcd3f4acdcb4fd7619bfdbd49dc336ce2908fe095aa7e7394fd896a03e48cb0"
# A line on either side outside each body, clear of eyes, gills, tail and dots.
FINS = (16, 77, 157, 216, 286, 340, 413, 469)
# One strip per lobe, left then upper right then lower right. A wedge that
# touches an outline is still visible inside the lobe. See especially b9.3.
LOBES = (
    ((24, 120, 31, 211), (40, 53, 49, 126), (49, 180, 59, 254)),
    ((90, 84, 98, 191), (107, 39, 116, 140), (120, 181, 130, 255)),
    ((166, 125, 174, 216), (184, 61, 192, 132), (190, 191, 198, 270)),
    ((253, 123, 261, 218), (273, 53, 282, 152), (274, 216, 282, 268)),
)


def bands(positions):
    """Inclusive runs of occupied rows (or columns)."""
    out = []
    for p in positions:
        if out and p == out[-1][1] + 1:
            out[-1] = (out[-1][0], p)
        else:
            out.append((p, p))
    return out


def rows(img, box, threshold):
    x0, y0, x1, y1 = box
    return bands(y for y in range(y0, y1)
                 if any(img.getpixel((x, y)) < threshold for x in range(x0, x1)))


def wedges(img, threshold):
    ink = {(x, y) for x in range(img.width) for y in range(img.height)
           if img.getpixel((x, y)) < threshold}
    result = ""
    for lo, hi in bands(sorted({x for x, _ in ink})):
        ys = [y for x, y in ink if lo <= x <= hi]
        mid = (min(ys) + max(ys)) / 2
        # Thick end above the midpoint means downward point.
        result += "v" if sum(y < mid for y in ys) > len(ys) / 2 else "^"
    return result


def check(pdf):
    if sha256(pdf.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError("Use the linked thesis edition. Its image coordinates are specific.")
    with TemporaryDirectory() as tmp:
        run(["pdfimages", "-f", "324", "-l", "330", "-png",
             str(pdf), str(Path(tmp) / "detail")], check=True)
        images = {}
        for file in Path(tmp).glob("*.png"):
            with Image.open(file) as src:
                images[src.size] = src.convert("L")
    fish, cuts, dots = (images[size] for size in [(486, 413), (293, 79), (313, 313)])
    trans = groups()
    for t in (100, 140, 180):
        print(f"Dark pixels < {t}/255")
        for i in range(4):
            sides = [rows(fish, (x, 130, x + 1, 344), t) for x in FINS[i*2:i*2+2]]
            if t == 140:
                print(f"  a1.{i+1} L R", *sides)
            assert tuple(map(len, sides)) == pair(trans["a1"][i])
        signs = wedges(cuts, t)
        assert "wedges:" + signs == trans["b2"][0]
        if t == 140:
            print("  b2.1", signs)
        for i, boxes in enumerate(LOBES):
            regions = [rows(dots, box, t) for box in boxes]
            if t == 140:
                print(f"  b9.{i+1} L RU RL", *regions)
            left, up, low = map(len, regions)
            assert f"loop:{left}/{up}+{low}" == trans["b9"][i]
        print("  a1, b2 and b9 agree with transcription.tsv")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
