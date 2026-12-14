"""Compare a manual transcription of Paris 50 with the existing Paris 62 key."""
import csv
import sys
from pathlib import Path

from PIL import Image, ImageDraw

root = Path(__file__).resolve().parent
folder = Path(sys.argv[1])
with (root / "concordance.tsv").open(encoding="utf8") as f:
    old = {int(r["index"]): r for r in csv.DictReader(f, delimiter="\t")
           if r["band"] == "D1"}

# Manual, from right to left. Keep the following hook as a control.
marks = [(1433, "و", "hook"), (1398, "ص", "loop on stem"),
         (1355, "ن", "wedge"), (1312, "د", "zigzag"),
         (1264, "ر", "low cross"), (1225, "و", "hook"),
         (1182, "س", "sloping teeth"), (1144, "و", "extended cup")]
sheet = Image.new("RGB", (720, 635), "white")
pen = ImageDraw.Draw(sheet)
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow("position x50 gloss50 shape50 D1 x62 common62 shape62".split())
for i, (x, letter, shape) in enumerate(marks, 1):
    r = old[i + 5]
    writer.writerow([i, x, letter, shape, i+5, r["x"], r["common"], r["shape"]])

for name, left, top, right, bottom, y, centers in [
        ("spice50", 1100, 350, 1460, 475, 25, [m[0] for m in marks]),
        ("D", 615, 221, 1035, 340, 315, [int(old[i]["x"]) for i in range(6, 14)]),
        ("first96", 635, 110, 1335, 290, 450, [])]:
    im = Image.open(folder / (name + ".jpg"))
    assert im.width == 1500 and im.height >= bottom
    strip = im.crop((left, top, right, bottom))
    if name == "spice50":
        strip = strip.resize((720, 250))
    offset = (720 - strip.width) // 2
    sheet.paste(strip, (offset, y))
    for i, x in enumerate(centers, 1):
        px = offset + (x-left) * strip.width / (right-left)
        pen.text((px-3, y-20), str(i), fill="black")
        pen.line((px, y-7, px, y-1), fill="red")
sheet.save(folder / "sandarac.png")
