"""Compare Gotha 106v rows 1–3 across the break between Paris D and E."""
from functools import lru_cache
from itertools import permutations
from pathlib import Path
import sys

from triangle import POSITIONS, distance, load, parse

# Physical order. A numeral token starts with one digit, then its x center.
DATA = {
    "G1": "9155 9210 9257 9294 |337 9360 |||||424 ta498 |||552 2596 9632 2665 |696 4726 |761 V790 ||||||||887",
    "G2": "9160 loopS249 ||||330 2394 ||434 sh480 ||536 ayn578 ||607 9652 ||||708 ha778 |800 4830 |||884 ta938",
    "D": ("|||||100 ha162 ||207 2247 ||||317 kha380 |423 S485 sh556 ta609 "
          "9660 9696 9739 9769 |790 9821 |||||882 ta942 |||993 41031 91072 21098 |1128 S1154 |1195 V1230 |||||||1320"),
    "E": POSITIONS["E"],
    "G3": POSITIONS["G3"],
}


def labels(name):
    return [s for s, _ in parse(DATA[name])]


def partition(rows, text, boundary):
    # Every row must receive a nonempty contiguous interval, with no free ends.
    @lru_cache(None)
    def cost(row, i, j):
        return distance(rows[row], text[i:j])

    splits = [(cost(0, 0, i) + cost(1, i, j) + cost(2, j, len(text)), i, j)
              for i in range(1, len(text)-1) for j in range(i+1, len(text))]
    best = min(splits)[0]
    print("forced break", min(t for t, i, j in splits if boundary in (i, j)))
    return [(total, i, j, cost(1, i, j)) for total, i, j in splits if total == best]


def report():
    old = load("A1299_tokens_v2.txt")
    d0 = load("BnF2764_view76_tokens.txt")["D"]
    g1, g2, g3, d, e = map(labels, ("G1", "G2", "G3", "D", "E"))
    assert g1 == old["106v_r1"]
    print("G2 changes", [(i, a, b) for i, (a, b) in
                          enumerate(zip(old["106v_r2"], g2, strict=True), 1) if a != b])
    right = d[10:]
    assert len(right) == len(g1) == 17
    print("G1 changes against D", [(i, x, y) for i, (x, y) in
                                    enumerate(zip(g1, right), 1) if x != y])
    for variant in (d0[8:], right, ["?"]+right[1:], ["?", "?"]+right[2:]):
        print("right edits", distance(g1, variant), "reverse", distance(g1, variant[::-1]))
    # Hold the earlier G3 start E.7 fixed. Left to right on E then on D.
    for trial, middle, upper in [("old D/G2", old["106v_r2"], d0), ("new", g2, d),
                                 ("filled", g2, d[:10]+["?"]+d[11:]),
                                 ("two filled", g2, d[:10]+["?", "?"]+d[12:]),
                                 ("omit bars", g2, d)]:
        def keep(row):
            return [x for x in row if trial != "omit bars" or not x.startswith("|")]

        rows = list(map(keep, (g3, middle, g1)))
        paris = keep(e[6:] + upper)
        print(trial, "break", len(keep(e[6:])), "optimal", partition(rows, paris, len(keep(e[6:]))))
        print("orders", sorted((distance(sum((rows[i] for i in order), []), paris), order)
                               for order in permutations(range(3))))
        print("middle reversed", distance(rows[0]+rows[1][::-1]+rows[2], paris))


def sheet(folder):
    from PIL import Image, ImageDraw
    out = Image.new("RGB", (1490, 710), "white")
    draw = ImageDraw.Draw(out)
    for key, top, box in [
        ("G1", 40, (120, 478, 985, 592)), ("D", 207, (20, 882, 1450, 997)),
        ("G2", 387, (120, 596, 985, 709)), ("E", 553, (20, 984, 1450, 1105))
    ]:
        with Image.open(folder / ("218.jpg" if key.startswith("G") else "first76.jpg")) as im:
            out.paste(im.crop(box), (20, top))
        draw.text((12, top-37), key, fill="black")
        for i, (_, x) in enumerate(parse(DATA[key]), 1):
            u = 20+x-box[0]
            draw.text((u, top-8), str(i), anchor="mb", fill="navy")
            draw.line((u, top-6, u, top), fill="red")
    out.save(folder / "middle.png")


if __name__ == "__main__":
    report()
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))
