"""Inventory tall J across both hands, compare X shapes and test candidate values."""
import csv
import json
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
# One-based positions and centres on BnF half-scale views.
J = [
    ("f160r", 6, 12, 166, 2936, 1585),
    ("f161r-end", 20, 29, 167, 3966, 2170),
    ("f207r", 5, 9, 215, 3289, 1399),
    ("f207r", 9, 12, 215, 3474, 1685),
    ("f207r", 13, 15, 215, 3653, 1974),
    ("f207r", 26, 27, 215, 4170, 2970),
    ("f207v", 7, 4, 216, 782, 1520),
    ("f207v", 8, 14, 216, 1330, 1617),
    ("f207v", 18, 9, 216, 1056, 2456),
    ("f207v", 22, 3, 216, 752, 2760),
    ("f208r", 9, 28, 216, 3470, 1753),
    ("f208r", 22, 18, 216, 2986, 2745),
]
X = [
    ("f158r", 2, 8, 164, 2938, 552),
    ("f158r", 18, 28, 164, 3980, 1965),
    ("f160r", 6, 9, 166, 2765, 1596),
    ("f161r", 4, 3, 167, 2703, 698),
    ("f207r", 12, 5, 215, 3218, 1913),
    ("f208r", 24, 24, 216, 3280, 2928),
    ("f208v", 3, 28, 217, 1843, 1198),
    ("f208v", 10, 17, 217, 1513, 1730),
    ("f209r", 3, 25, 217, 4158, 647),
    ("f158r", 1, 8, 164, 2920, 459),
    ("f158r", 3, 3, 164, 2610, 625),
    ("f158r", 3, 9, 164, 2920, 625),
    ("f161r", 4, 27, 167, 4041, 682),
    ("f160r", 5, 2, 166, 2370, 1515),
    ("f160r", 6, 25, 166, 3765, 1490),
    ("f158r", 18, 13, 164, 3230, 1985),
    ("f161r", 4, 20, 167, 3678, 691),
    ("f161r-end", 20, 30, 167, 4011, 2163),
]


def sheet(folder):
    from PIL import Image, ImageDraw
    folder.mkdir(exist_ok=True, parents=True)
    out = Image.new("L", (720, 840), 255)
    draw = ImageDraw.Draw(out)
    for j, (f, n, i, view, x, y) in enumerate(J + X):
        ark = "btv1b9063927n" if view >= 215 else "btv1b90639282"
        url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{view}/full/pct:50/0/default.jpg"
        path = folder / f"{view}.jpg"
        if not path.exists():
            subprocess.run(["curl", "-fsSL", "--retry", "2", url, "-o", str(path)], check=True)
        a, b = 120*(j % 6), 168*(j // 6)
        with Image.open(path) as page:
            out.paste(page.crop((x-32, y-39, x+32, y+39)).resize((118, 144)), (a, b))
        draw.text((a+15, b+146), f"{f[:5]}.{n}.{i}", fill=0)
    out.save(folder / "tall_j.png")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))
    signs = {}
    for path in BASE.glob("f*/lines.tsv"):
        with path.open() as src:
            for row in csv.DictReader(src, delimiter="\t"):
                signs[path.parent.name, int(row["line"])] = row["signs"].split()
    for token, cases in [("J", J), ("X-flat", X[4:9]), ("x", X[2:3])]:
        assert {(f, n, i) for (f, n), row in signs.items()
                for i, t in enumerate(row, 1) if t == token} == {c[:3] for c in cases}
    for f, n, i, *_ in X[:2] + X[3:4] + X[9:]:
        assert signs[f, n][i-1] == "X", (f, n, i)
    first = json.loads((BASE / "key_hand1_v3.json").read_text())
    second = json.loads((BASE / "key_hand2.json").read_text())
    assert (first["J"], second["J"]) == ("s", "a")
    assert signs["f161r-end", 16][5:8] == signs["f161v", 5][13:16] == ["4", "X", "7"]
    assert signs["f161r-end", 20][-3:] == ["J", "X", "7"]
    assert signs["f161r", 4][3:8] == signs["f208v", 10][17:22] == "w H L z q".split()
    for f, n, test in [
        ("f158r", 2, "escha[p?]ee"), ("f158r", 18, "mandeau"),
        ("f160r", 6, "a[p?]ar[a?]nce"), ("f161r", 4, "la[p?]oinctement"),
        ("f161r-end", 20, "pareilement|[a?]ux"), ("f208v", 10, "a[p]oincter"),
    ]:
        script = BASE / ("f161v" if f.startswith("f1") else "f209v") / "replay.py"
        result = subprocess.check_output([sys.executable, script, "--folio", f, "--proposed"],
                                         text=True)
        row = dict(r.split("\t") for r in result.splitlines())[f"{n:02}"]
        assert test in row, (f, n, row)
        print(f, n, row)
