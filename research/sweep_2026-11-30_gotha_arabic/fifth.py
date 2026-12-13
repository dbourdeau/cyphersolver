"""Test the line break in the fifth panel against the other Paris panels."""
from pathlib import Path
import sys

# 9 = loop with descending stem, | = isolated upright, c = open curl,
# a = double rising stroke, d = dot cluster, s = bent snake.
# Other forms in the five comparison panels are each counted as one X.
# Each pair is the last two populated interior lines on Paris view 63.
PARIS = {
    1: ("X|X9||X", "X9||cX||"),
    2: ("XXXXXX", "9||XXX|||"),
    3: ("9|X||X9X", "XXXXXX"),
    4: ("XXX", "XXXX9"),
    5: ("9|||c9|||a", "|||s9||c|"),
    6: ("X9||X9XX", "X||X9||X9"),
}
GOTHA = "9|||c9|||ad|||99||c|"
GX = [552, 518, 505, 487, 444, 396, 376, 365, 353, 325, 292, 279, 271, 262,
      244, 223, 208, 197, 178, 153]
PX = [[1450, 1417, 1401, 1378, 1345, 1296, 1241, 1224, 1201, 1128],
      [1446, 1426, 1403, 1354, 1307, 1240, 1216, 1173, 1093]]


def distance(a, b):
    prev = list(range(len(b)+1))
    for i, x in enumerate(a, 1):
        row = [i]
        for j, y in enumerate(b, 1):
            row.append(min(row[-1]+1, prev[j]+1, prev[j-1]+(x != y)))
        prev = row
    return prev[-1]


def check():
    for mode, keep in [("forms", "9|cads"), ("coarse", "9|"), ("no bars", "9cads"), ("coarse no bars", "9")]:
        def reduce_row(row):
            return "".join(x if x in keep else "X" for x in row
                           if "no bars" not in mode or x != "|")
        g = reduce_row(GOTHA)
        pairs = [tuple(map(reduce_row, lines)) for lines in PARIS.values()]
        scores = [distance(g, a+b) for a, b in pairs]
        print(mode, scores)
        assert scores.index(min(scores)) == 4 and scores.count(min(scores)) == 1
        a, b = pairs[4]
        print("reversed lines", distance(g, b+a))
        if mode == "forms":
            splits = [distance(g[:i], a)+distance(g[i:], b) for i in range(len(g)+1)]
            print("optimal splits", [i for i, d in enumerate(splits) if d == min(splits)])
            assert scores[4] == 2
    assert len(GOTHA) == len(GX) == 20
    assert GOTHA.count("|") == 12
    assert [len(s) for s in PARIS[5]] == list(map(len, PX))
    lines = ["column\tG_shape\tG_x\tP_shape\tP_x\tP_row"]
    p = PARIS[5][0] + "-" + PARIS[5][1]
    xs = PX[0] + ["-"] + PX[1]
    for i, (g, x, y, z) in enumerate(zip(GOTHA, GX, p, xs), 1):
        row = 2 if i <= 10 else ("-" if i == 11 else 3)
        lines.append(f"{i}\t{g}\t{x}\t{y}\t{z}\t{row}")
    assert [i for i, (a, b) in enumerate(zip(GOTHA, p), 1) if a != b] == [11, 15]
    return "\n".join(lines)+"\n"


def sheet(folder):
    from PIL import Image, ImageDraw
    g = Image.open(folder / "240.jpg")
    p = Image.open(folder / "pa5.jpg")
    assert g.size == (1836, 2580) and p.width == 1500
    out = Image.new("RGB", (1510, 1120), "white")
    draw = ImageDraw.Draw(out)
    out.paste(p, (5, 322))
    for scan, box, x, y, centres, first in [
        (g, (123, 742, 580, 875), 505, 30, GX, 1),
        (p, (1030, 509, 1480, 593), 265, 200, PX[0], 1),
        (p, (1030, 582, 1480, 679), 775, 200, PX[1], 12),
    ]:
        out.paste(scan.crop(box), (x, y))
        for i, u in enumerate(centres, first):
            v = x+u-box[0]
            color = "red" if i in (11, 15) else "navy"
            draw.line((v, y-7, v, y), fill=color)
            draw.text((v, y-9-10*(i % 2)), str(i), fill=color, anchor="mb")
    out.save(folder / "fifth.png")


if __name__ == "__main__":
    assert check() == Path(__file__).with_suffix(".tsv").read_text(encoding="utf8")
    if len(sys.argv) > 1:
        sheet(Path(sys.argv[1]))
