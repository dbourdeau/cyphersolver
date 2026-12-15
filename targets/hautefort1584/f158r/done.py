"""Compare every 2 and K on f. 158r. An optional directory enables image output."""
import csv
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
URL = ("https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/"
       "f164/4780,780,3460,4800/1730,/0/default.jpg")
# Physical line and one-based sign position, then centre on the normalized page.
SITES = [
    (5, 1, 98, 305), (13, 3, 174, 817), (25, 13, 495, 1580),
    (5, 4, 202, 305), (5, 22, 862, 294), (6, 27, 966, 350),
    (7, 15, 599, 425), (10, 5, 257, 629), (12, 13, 572, 742),
    (13, 17, 665, 802), (20, 33, 1144, 1216), (21, 8, 373, 1323),
    (21, 28, 1025, 1291), (23, 3, 174, 1460),
]


def check():
    key = json.loads((HERE.parent / "key_hand1_v3.json").read_text())
    with (HERE / "lines.tsv").open() as f:
        rows = {int(r["line"]): r["signs"].split() for r in csv.DictReader(f, delimiter="\t")}
    observed = {(line, i): t for line, signs in rows.items()
                for i, t in enumerate(signs, 1) if t in {"2", "K"}}
    for line, i, _, _ in SITES:
        print(line, i, observed[line, i], key[observed[line, i]])
    assert observed == {(line, i): "2" if j < 3 else "K"
                        for j, (line, i, _, _) in enumerate(SITES)}
    for line, start, word in [(13, 1, "doner"), (25, 11, "done")]:
        signs = rows[line][start-1:start-1+len(word)]
        assert "".join(key[t] for t in signs) == word
        print(line, signs, word)


def compare(folder):
    from PIL import Image, ImageDraw
    folder.mkdir(exist_ok=True)
    page = folder / "recto.jpg"
    if not page.exists():
        subprocess.run(["curl", "-fsSL", URL, "-o", str(page)], check=True)
    im = Image.open(page).convert("L").resize((1211, 1680))
    sheet = Image.new("L", (700, 252), 255)
    draw = ImageDraw.Draw(sheet)
    for j, (line, i, x, y) in enumerate(SITES):
        left, top = j % 7 * 100, j // 7 * 126
        sheet.paste(im.crop((x-24, y-24, x+24, y+24)).resize((96, 96)), (left, top))
        draw.text((left+27, top+99), f"{line}.{i}", fill=0)
    sheet.save(folder / "signs.png")


if __name__ == "__main__":
    check()
    if len(sys.argv) == 2:
        compare(Path(sys.argv[1]))
