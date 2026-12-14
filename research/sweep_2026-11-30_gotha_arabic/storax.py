"""Align the proposed reading on Paris 50 with visible repeats and two controls."""
import csv
import sys
from pathlib import Path

from PIL import Image, ImageDraw

root = Path(__file__).resolve().parent
folder = Path(sys.argv[1])
with (root / "concordance.tsv").open(encoding="utf8") as f:
    h = {int(r["index"]): r for r in csv.DictReader(f, delimiter="\t")
         if r["band"] == "H1"}
with (root / "sandarac.tsv").open(encoding="utf8") as f:
    lower = {int(r["position"]): r for r in csv.DictReader(f, delimiter="\t")}

# No global key assignments. The position of each tick is in the original JPEG.
upper = [(803, "barred angle"), (759, "cup"), (719, "V"),
         (677, "loop with foot"), (604, "sloping teeth"), (572, "T"),
         (536, "cup"), (496, "branch"), (464, "loop with foot"),
         (402, "hook"), (373, "loop on stem")]
letters = "ميعهسايلهوص"
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow("index x50 shape gloss first_same_shape lower50 H1 common46".split())
seen = {}
for i, ((x, shape), letter) in enumerate(zip(upper, letters, strict=True), 1):
    first = seen.get(shape, "")
    seen.setdefault(shape, i)
    match = [j for j, r in lower.items() if r["shape50"] == shape]
    old = h[i+4] if i <= 4 else {}
    w.writerow([i, x, shape, letter, first, ",".join(map(str, match)),
                old.get("index", ""), old.get("common", ".")])

sheet = Image.new("RGB", (1000, 592), "white")
pen = ImageDraw.Draw(sheet)
for name, bounds, x0, y0, scale, ticks in [
    ("spice50", (340, 246, 840, 376), 0, 25, 2, [x for x, _ in upper]),
    ("spice50", (1156, 343, 1460, 470), 10, 326, 1,
     [int(lower[i]["x50"]) for i in range(1, 8)]),
    ("H", (1080, 200, 1300, 319), 349, 326, 1,
     [int(h[i]["x"]) for i in range(5, 9)]),
    ("liquid96", (888, 352, 1268, 479), 610, 326, 1, []),
]:
    im = Image.open(folder / (name + ".jpg"))
    assert im.width == 1500 and im.height >= bounds[3]
    strip = im.crop(bounds)
    sheet.paste(strip.resize((strip.width*scale, strip.height*scale)), (x0, y0))
    for j, x in enumerate(ticks, 1):
        pos = x0 + scale*(x-bounds[0])
        pen.text((pos-4, y0-22), str(j), fill="black")
        pen.line((pos, y0-7, pos, y0-1), fill="red")
# Compare repeated signs at the same scale, including a possible third ya.
for pos, x in enumerate([759, 536, 203, 677, 464]):
    tile = Image.open(folder / "spice50.jpg").crop((x-20, 253, x+20, 376))
    sheet.paste(tile, (300 + 85*pos, 465))
sheet.save(folder / "storax.png")
