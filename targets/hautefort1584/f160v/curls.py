"""Inventory the two curl forms in the unmasked edition of 160v.1–15."""
import csv
import gzip
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
# In page order on the region starting at 950,720 at scale 5/11.
CENTRES = [
 [(290,208),(1042,218),(1141,217),(1466,223)],
 [(310,300),(1062,300),(1490,298)],
 [(212,380),(446,385),(1123,390)], [],
 [(123,576),(381,576),(953,578),(1434,565)],
 [(292,673),(974,666)],
 [(194,769),(454,763),(554,762),(970,756)],
 [(907,849),(1290,846)],
 [(734,944),(1260,934)],
 [(301,1032),(1125,1027)],
 [(1026,1111)],
 [(397,1209),(774,1197),(1288,1187)],
 [(881,1291),(1288,1279)],
 [(746,1392)],
 [(206,1490),(596,1483),(976,1483)]
]

# Short returns formerly left as D. See curl_matches.py for the S comparison.
OPEN = {(3, 7), (5, 2), (5, 15), (8, 22)}
LOWER = {(1, 23), (6, 4), (7, 9), (7, 16), (10, 20), (14, 12), (15, 3), (15, 10)}
# (line, position of first sign, length) for each word, excluding d’ in d’estre.
WORDS = [(6, 15, 6), (7, 1, 6), (7, 7, 13), (8, 13, 6), (9, 11, 9),
         (9, 21, 5), (9, 26, 8), (11, 18, 4), (12, 5, 5), (13, 11, 4), (15, 17, 6)]


def inventory():
    key = json.loads((HERE.parent / "key_hand1_v3.json").read_text())
    with (HERE / "lines.tsv").open() as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    sites, stream, offset = [], [], {}
    for row, points in zip(rows, CENTRES, strict=True):
        line = int(row["line"])
        curls = []
        for i, sign in enumerate(row["signs"].split(), 1):
            offset[line, i] = len(stream)
            stream.append(key.get(sign, "?"))
            if sign in {"D", "S"}:
                curls.append((line, i, sign))
        for (n, i, sign), (x, y) in zip(curls, points, strict=True):
            kind = "open" if (n, i) in OPEN else "lower" if (n, i) in LOWER else "upper"
            print(n, i, kind, sign)
            assert sign == ("D" if kind == "lower" else "S")
            sites.append((n, i, x, y))
    assert len(sites) == 36
    with gzip.open(HERE.parents[2] / "lang/lexicons/fr.json.gz") as source:
        lex = json.load(source)
    for line, i, size in WORDS:
        start = offset[line, i]
        word = "".join(stream[start:start+size])
        other = word.replace("s", "m", 1)
        print(line, i, word, lex.get(word, 0), other, lex.get(other, 0))
        assert word in lex and other not in lex
    return sites


def compare(folder, sites):
    from PIL import Image, ImageDraw
    folder.mkdir(exist_ok=True)
    page = Image.new("L", (3450, 3300), 255)
    for i in range(3):
        for j in range(3):
            path = folder / f"{i}{j}.jpg"
            region = f"{950+1150*i},{900+1100*j},1150,1100"
            url = ("https://openapi.bnf.fr/iiif/image/v3/ark:/12148/"
                   f"btv1b90639282/f167/{region}/1150,/0/default.jpg")
            if not path.exists():
                subprocess.run(["curl", "-fsSL", "--retry", "2", url, "-o", str(path)], check=True)
            with Image.open(path) as tile:
                assert tile.size == (1150, 1100)
                page.paste(tile, (i*1150, j*1100))
    sheet = Image.new("L", (990, 600), 255)
    draw = ImageDraw.Draw(sheet)
    for j, (n, i, x, y) in enumerate(sites):
        a, b = 110*(j % 9), 150*(j // 9)
        x, y = round(2.2*x), round(2.2*y)-180
        sheet.paste(page.crop((x-54, y-57, x+54, y+57)), (a, b))
        draw.text((a+30, b+115), f"{n}.{i}", fill=0)
    sheet.save(folder / "curls.png")


if __name__ == "__main__":
    sites = inventory()
    if len(sys.argv) == 2:
        compare(Path(sys.argv[1]), sites)
