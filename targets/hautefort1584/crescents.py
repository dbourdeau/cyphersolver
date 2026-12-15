"""Test the two crescent labels and collect the q/Q controls on 161r.1–6."""
import csv
import gzip
import json
from pathlib import Path
import re
import subprocess
import sys

BASE = Path(__file__).resolve().parent
# Folio, line, position including dividers, view and centre at half size.
CROPS = [
    ("f158r", 15, 12, 164, 3214, 1730),
    ("f158r", 18, 8, 164, 2946, 2002),
    ("f158v", 6, 18, 165, 1604, 874),
    ("f160v", 6, 10, 167, 1236, 1104),
    ("f208r", 10, 11, 216, 2737, 1814),
    ("f161r", 2, 1, 167, 2582, 520),
    ("f161r-end", 16, 14, 167, 3224, 1815),
    ("f161v", 9, 16, 168, 1237, 1107),
]
BARS = [
    [(2781, 468), (2964, 469), (3475, 457), (3778, 457)],
    [(2770, 549), (3624, 542)],
    [(3585, 634), (3747, 630)],
    [(3011, 724), (3065, 721), (3740, 725)],
    [(2855, 819), (3127, 813), (3178, 812), (3992, 803)],
    [(2634, 917), (3610, 904), (3884, 898), (3980, 891)],
]


def check():
    key = json.loads((BASE / "key_hand1_v3.json").read_text())
    other = json.loads((BASE / "key_hand2.json").read_text())
    assert key["c"] == "c" and key["C2"] == "?" and other["c"] == "l"
    signs = {}
    for path in sorted(BASE.glob("f*/lines.tsv")):
        with path.open() as src:
            for row in csv.DictReader(src, delimiter="\t"):
                signs[path.parent.name, int(row["line"])] = row["signs"].split()
    sites = {(f, n, i) for (f, n), line in signs.items() if f.startswith("f1")
             for i, t in enumerate(line, 1) if t in {"c", "C2"}}
    assert sites == {p[:3] for p in CROPS if p[0].startswith("f1")}
    for j, (f, n, i, *_) in enumerate(CROPS):
        assert signs[f, n][i-1] == ("c" if j < 5 else "C2")
    with gzip.open(BASE.parents[1] / "lang/lexicons/fr.json.gz") as src:
        lex = json.load(src)
    for label, frames, expected in [
        ("c", [signs["f158r", 15][10:15], signs["f158r", 18][6:8],
               signs["f158v", 6][17:19], signs["f160v", 6][9:13]], "l"),
        ("C2", [signs["f161r", 1][-3:] + signs["f161r", 2][:3],
                signs["f161r-end", 16][8:22], signs["f161v", 9][13:20]], "f"),
    ]:
        values = []
        for tokens in frames:
            mask = "".join("_" if t == label else key[t] for t in tokens)
            rx = re.compile(mask.replace("_", "([a-z]{1,2})" if label == "C2" else "([a-z])"))
            hits = {w: m[1] for w in lex if (m := rx.fullmatch(w))}
            print(mask, sorted(hits))
            values.append(set(hits.values()))
        common = set.intersection(*values)
        print(label, common)
        assert common == {expected}
    assert "".join(other[t] for t in signs["f208r", 10][10:14]) == "leur"
    parallel = (BASE / "f208v/decryption.tsv").read_text().splitlines()
    assert (parallel[9].split()[1] + parallel[10].split()[1]).find("laquerele") >= 0
    for n, i in [(2, 19), (4, 21), (6, 2)]:
        assert signs["f161r", n][i-1] == "Q"
    return signs


def images(folder, signs):
    from PIL import Image, ImageDraw
    folder.mkdir(exist_ok=True)
    pages = {}
    for v in (164, 165, 166, 167, 168, 216):
        code = "btv1b9063927n" if v == 216 else "btv1b90639282"
        url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{code}/f{v}/full/pct:50/0/default.jpg"
        path = folder / f"{v}.jpg"
        if not path.exists():
            subprocess.run(["curl", "-fsSL", "--retry", "2", url, "-o", str(path)], check=True)
        pages[v] = Image.open(path).convert("L")
    sheet = Image.new("L", (960, 514), 255)
    draw = ImageDraw.Draw(sheet)
    for j, (f, n, i, v, x, y) in enumerate(CROPS):
        sheet.paste(pages[v].crop((x-30, y-36, x+30, y+36)).resize((110, 132)), (120*j, 0))
        draw.text((120*j+12, 135), f"{f[1:]}.{n}.{i}", fill=0)
    for j, (v, x, y) in enumerate([(167, 820, 1040), (216, 2420, 1740), (166, 2360, 920)]):
        sheet.paste(pages[v].crop((x, y, x+960, y+120)), (0, 154+120*j))
    sheet.save(folder / "crescents.png")
    sheet = Image.new("L", (520, 840), 255)
    draw = ImageDraw.Draw(sheet)
    for n, points in enumerate(BARS, 1):
        positions = [i for i, t in enumerate(signs["f161r", n], 1) if t in ("q", "Q")]
        for j, (i, (x, y)) in enumerate(zip(positions, points, strict=True)):
            a, b = j*130, (n-1)*140
            sheet.paste(pages[167].crop((x-46, y-58, x+46, y+58)), (a+16, b))
            draw.text((a+42, b+117), f"{n}.{i}", fill=0)
    sheet.save(folder / "bars.png")


if __name__ == "__main__":
    signs = check()
    if len(sys.argv) == 2:
        images(Path(sys.argv[1]), signs)
