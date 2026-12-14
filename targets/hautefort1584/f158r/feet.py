"""Check all b and 6 labels and compare the last six local controls."""
from pathlib import Path
import csv
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
CHANGES = {("f158r", 21, 12): ("b", "6"), ("f161r-end", 23, 17): ("6", "S2")}


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def site(row):
    return row["folio"], int(row["line"]), int(row["position"])


def check(rows):
    old = {site(row): row["before"] for row in rows}
    now = {}
    for p in sorted(BASE.glob("f1*/lines.tsv")):
        for row in read(p):
            for i, t in enumerate(row["signs"].split(), 1):
                now[p.parent.name, int(row["line"]), i] = t
    expected = {loc for loc, t in now.items() if t in ("b", "6", "Y")
                or (loc[0] == "f161r-end" and t == "S2")}
    assert len(rows) == len(old) == 36 and set(old) == expected
    assert {loc: (t, now[loc]) for loc, t in old.items() if now[loc] != t} == CHANGES
    key = json.loads((BASE / "key_hand1_v3.json").read_text())
    for f, n, start, length, word in [("f158r", 11, 21, 3, "bon"), ("f158r", 21, 12, 8, "bourrera"),
                                      ("f158r", 21, 24, 4, "fort"), ("f161r-end", 23, 13, 9, "trauailer")]:
        letters = [now[f, n, i] for i in range(start, start+length)]
        result = "".join(key[c] for c in letters)
        print(f, n, letters, result)
        assert result == word
    args = [sys.executable, BASE / "f161v/replay.py", "--folio", "f161r-end"]
    assert "delafi[Y]ede" in subprocess.check_output(args, text=True)
    assert "delafi[tt?]ede" in subprocess.check_output(args + ["--proposed"], text=True)


def page(view, folder):
    from PIL import Image
    path = folder / f"{view}.jpg"
    if not path.exists():
        url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f{view}/full/pct:50/0/default.jpg"
        subprocess.run(["curl", "-fsSL", "--retry", "2", url, "-o", str(path)], check=True)
    return Image.open(path).convert("L")


def images(rows, folder):
    from PIL import Image, ImageDraw
    folder.mkdir(exist_ok=True)
    out = Image.new("L", (900, 960), 255)
    draw = ImageDraw.Draw(out)
    pages = {}
    for j, row in enumerate(rows):
        f, n, i = site(row)
        view, x, y = (int(row[k]) for k in ("view", "x", "y"))
        if view not in pages:
            pages[view] = page(view, folder)
        a, b = 150*(j%6), 160*(j//6)
        out.paste(pages[view].crop((x-36, y-36, x+36, y+36)).resize((134, 134)), (a+8, b))
        draw.text((a+30, b+136), f"{f[1:]}.{n}.{i}", fill=0)
    out.save(folder / "feet.png")
    forks = [(164, 2505, 2680), (166, 2930, 2640), (167, 2002, 1690), (167, 3896, 2361)]
    strip = Image.new("L", (700, 160), 255)
    for j, (view, x, y) in enumerate(forks):
        if view not in pages:
            pages[view] = page(view, folder)
        tile = pages[view].crop((x-43, y-40, x+43, y+40))
        strip.paste(tile.resize((172, 160)), (j*175, 0))
    strip.save(folder / "forks.png")


if __name__ == "__main__":
    rows = read(HERE / "feet.tsv")
    check(rows)
    if len(sys.argv) == 2:
        images(rows, Path(sys.argv[1]))
