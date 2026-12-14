"""Compare the two closed G candidates with every G and b on f. 208v."""
import csv
import json
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
# Line, sign, centre on quarter-size view 217 relative to (225, 450).
G = [(3,14,379,138), (3,21,524,141), (3,27,672,145), (4,10,282,171),
     (4,18,452,174), (5,26,640,214), (5,28,688,214), (7,22,621,290),
     (10,4,202,405), (10,26,747,410), (11,16,488,453), (12,11,366,495),
     (14,3,171,576), (16,11,358,662), (18,17,513,746), (19,12,385,788),
     (22,8,279,910), (22,11,365,911)]
B = [(2,27,720,118), (9,25,693,369), (14,17,566,576), (16,18,526,665),
     (23,4,190,953), (24,11,376,996)]
TEST = [(8,2,147,323)]
URL = "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f{}/full/pct:50/0/default.jpg"


def check():
    def rows(folio):
        with (BASE / folio / "lines.tsv").open() as source:
            return {int(r["line"]): r["signs"].split()
                    for r in csv.DictReader(source, delimiter="\t")}

    page = rows("f208v")
    for label, sites in [("G", G + TEST), ("b", B)]:
        assert {(n, i) for n, row in page.items()
                for i, c in enumerate(row, 1) if c == label} == {p[:2] for p in sites}
    name = rows("f207v")
    key = json.loads((BASE / "key_hand2.json").read_text())
    for signs, expected in [(name[8][22:] + name[9][:4], "alexandre"),
                            (rows("f207r")[12][18:27], "alexandre"),
                            (page[8][:6], "vousapleu")]:
        text = "".join(key[s] for s in signs)
        assert text == expected, text
        print(text)


def compare(folder):
    from PIL import Image, ImageDraw
    folder.mkdir(parents=True, exist_ok=True)
    sheet = Image.new("L", (900, 800), 255)
    draw = ImageDraw.Draw(sheet)
    for view in (216, 217):
        path = folder / f"{view}.jpg"
        if not path.exists():
            subprocess.run(["curl", "-fsSL", "--retry", "2", URL.format(view), "-o", str(path)], check=True)
        with Image.open(path) as page:
            for j, (line, sign, x, y) in enumerate(G + B + TEST + [(8,23,680,23)]):
                if (view == 216) != (j == 25):
                    continue
                x, y = 450 + 2*x, (1550 if view == 216 else 900) + 2*y
                a, b = 150*(j % 6), 160*(j // 6)
                sheet.paste(page.crop((x-24,y-28,x+24,y+28)).resize((120,140)), (a,b))
                draw.text((a+5,b+141), f"{view}  {line}.{sign}", fill=0)
    sheet.save(folder / "closed_g.png")


if __name__ == "__main__":
    check()
    if len(sys.argv) == 2:
        compare(Path(sys.argv[1]))
