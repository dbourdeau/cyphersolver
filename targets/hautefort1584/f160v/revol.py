"""Replay 160v.14 with the native tiles downloaded by curls.py."""
import csv
import gzip
import json
from pathlib import Path
import sys

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
folder = Path(sys.argv[1])
key = json.loads((HERE.parent / "key_hand1_v3.json").read_text())
with (HERE / "lines.tsv").open() as source:
    rows = {int(r["line"]): r["signs"].split() for r in csv.DictReader(source, delimiter="\t")}
with gzip.open(HERE.parents[2] / "lang/lexicons/fr.json.gz") as source:
    lex = json.load(source)
for initial in "b6":
    for middle in "TP":
        signs = rows[14][2:11]
        signs[0], signs[3] = initial, middle
        word = "".join(key[s] for s in signs)
        print(initial, middle, word, lex.get(word, 0))
assert "".join(key[s] for s in rows[14][2:11]) == "frequente"
assert "".join(key[s] for s in rows[14][15:22]) == "dereuol"

page = Image.new("L", (3450, 3300))
for i in range(3):
    for j in range(3):
        with Image.open(folder / f"{i}{j}.jpg") as tile:
            page.paste(tile, (i*1150, j*1100))

# Manual centres relative to the crop at 950,900 on view 167.
sites = [
    (14,3,530,2900), (11,12,1225,2265), (14,6,870,2910), (8,7,940,1690),
    (14,21,2785,2880), (8,2,290,1690), (14,8,1140,2880), (14,17,2330,2870),
    (14,5,751,2918), (14,10,1425,2910), (14,11,1526,2910), (14,19,2567,2880),
]
sheet = Image.new("L", (720, 600), 255)
draw = ImageDraw.Draw(sheet)
for index, (line, pos, x, y) in enumerate(sites):
    sign = rows[line][pos-1]
    left, top = index % 4 * 180, index // 4 * 200
    draw.text((left+12, top), f"{line}.{pos}   {sign} = {key[sign]}", fill=0)
    sheet.paste(page.crop((x-84, y-75, x+84, y+101)), (left+6, top+18))
    if sign in ("q", "Q"):
        band = page.crop((x-44, y+39, x+44, y+85))
        for threshold in (150, 170, 190):
            peak = max(sum(band.getpixel((i,j)) < threshold for i in range(band.width))
                       for j in range(band.height))
            print(pos, sign, threshold, peak)
sheet.save(folder / "revol.png")
