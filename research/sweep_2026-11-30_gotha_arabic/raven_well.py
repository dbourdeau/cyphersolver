"""Compare the upper three columns on Paris view 63 to the earlier six-panel sample."""
from itertools import permutations
from pathlib import Path
import sys

from fifth import PARIS, distance

# Same two interior rows as fifth.py. Read each row right to left.
# Rightmost sign of A2 has a descending stem and a split top.
UPPER = {"A": ("9XX", "XXXX9"), "B": ("9|||X9|||X", "|||X9|||X"),
         "C": ("X9||X9||XXX", "X9||X9X9")}


def test(upper, mode):
    def shape(s):
        return "".join(c if c in "9|" else "X" for c in s if mode != "omit" or c != "|")

    def compare(a, b):
        x, y = map(shape, a)
        u, v = map(shape, b)
        if mode == "join":
            return distance(x+y, u+v)
        return distance(x, u)+distance(y, v)

    scores = [[compare(a, b) for b in PARIS.values()] for a in upper.values()]
    ranked = sorted((sum(row[j-1] for row, j in zip(scores, p)), p)
                    for p in permutations(PARIS, 3))
    print(mode, scores, ranked[:4])
    return ranked


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("RGB", (1530, 2010), "white")
    draw = ImageDraw.Draw(out)
    for stem, label, box, y in [
        ("well", "Paris 63 upper: C / B / A", (0, 210, 1500, 722), 30),
        ("strip", "Paris 63 lower: 4 / 3 / 2 / 1, then 6 / 5", (0, 125, 1500, 813), 575),
        ("238", "Gotha 116v", (133, 1510, 1055, 2120), 1305),
        ("240", "Gotha 117v below the panels", (122, 1470, 1060, 2010), 1490),
    ]:
        with Image.open(folder / (stem + ".jpg")) as im:
            crop = im.crop(box)
            x = 10
            if stem == "240":
                x = 932
                crop.thumbnail((590, 475))
            draw.text((x, y-20), label, fill="black")
            out.paste(crop, (x, y))
    out.save(folder / "raven_well.png")


if __name__ == "__main__":
    for a in ("9XX", "XXX"):
        for mode in ("rows", "join", "omit"):
            ranked = test({**UPPER, "A": (a, UPPER["A"][1])}, mode)
            assert len(ranked) == 120 and ranked[0][1] == (4, 5, 6)
            assert ranked[0][0] < ranked[1][0]
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))
