"""Compare the lower strokes of S and K in BnF fr. 15568, 207r.1–14."""
import csv
import json
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
# Line, one-based sign number, centre relative to (2900,1050) at 50%.
TEST = (6, 27, 1078, 386)
S = [(2, 3, 146, 128), (2, 36, 1280, 107), (3, 28, 1142, 176),
     (5, 7, 319, 344), (5, 34, 1409, 294), (7, 5, 278, 487),
     (7, 11, 551, 481), (7, 30, 1403, 448),
     (10, 9, 409, 710), (10, 21, 988, 691), (11, 26, 1214, 752),
     (12, 11, 592, 852), (13, 12, 584, 927)]
K = [(3, 1, 63, 201), (3, 10, 461, 203), (5, 2, 103, 351),
     (8, 6, 280, 570), (8, 31, 1390, 515),
     (10, 10, 471, 711), (11, 1, 80, 796), (12, 29, 1398, 807),
     (14, 9, 461, 1009)]
URL = "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f215/full/pct:50/0/default.jpg"


def check():
    with (BASE / "lines.tsv").open() as source:
        rows = {int(r["line"]): r["signs"].split() for r in csv.DictReader(source, delimiter="\t")}
    for label, sites in [("S", S + [TEST]), ("K", K)]:
        assert {(n, i) for n, row in rows.items() if n <= 14
                for i, c in enumerate(row, 1) if c == label} == {p[:2] for p in sites}
    key = json.loads((BASE.parent / "key_hand2.json").read_text())
    assert key["K"] == "t"
    phrase = "".join(key[s] for s in rows[6][10:] + rows[7][:2])
    assert phrase == "cinquantemilescusendeniers", phrase
    for name in ("f207r", "f207-209"):
        for lang, words in [("fr", "cinquante mil escus en deniers"), ("en", "fifty thousand écus in cash")]:
            assert words in (BASE.parent / name / f"reading_{lang}.txt").read_text()
    print(phrase)


def drop(im, x, y, cutoff):
    def bottom(left, right):
        return max(dy for dy in range(31) for dx in range(left, right+1)
                   if im.getpixel((x+dx, y+dy)) < cutoff)
    return bottom(0, 25) - bottom(-19, -8)


def compare(folder):
    from PIL import Image, ImageDraw
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "215.jpg"
    if not path.exists():
        subprocess.run(["curl", "-fsSL", "--retry", "2", URL, "-o", str(path)], check=True)
    with Image.open(path) as page:
        im = page.crop((2900, 1050, 4350, 2160)).convert("L")
    sheet = Image.new("L", (900, 688), 255)
    draw = ImageDraw.Draw(sheet)
    for j, (n, i, x, y) in enumerate([TEST] + S + K):
        label = "?" if not j else "S" if j <= len(S) else "K"
        values = [drop(im, x+dx, y, t) for dx in range(-2, 3) for t in range(160, 201, 10)]
        caption = f"{n}.{i} {label} {min(values)}..{max(values)}"
        print(caption)
        a, b = 150*(j % 6), 172*(j // 6)
        sheet.paste(im.crop((x-31, y-32, x+31, y+32)).resize((144, 148)), (a, b))
        draw.text((a+8, b+149), caption, fill=0)
        assert min(values) >= 2 if label == "K" else max(values) <= 1, caption
    sheet.save(folder / "escus.png")


if __name__ == "__main__":
    check()
    if len(sys.argv) == 2:
        compare(Path(sys.argv[1]))
