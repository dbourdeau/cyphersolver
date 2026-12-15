"""Check the contexts and optionally collect the six signs at equal scale."""
import csv
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
# Folio, line, one-based sign, view, centre at 50%, left context, label, right context.
SITES = [
    ("f158r", 2, 20, 164, 3532, 564, "z 8 S q Q", "f2", "& W"),
    ("f161r", 2, 22, 167, 3794, 520, "9 8 O L H Q n 8", "f2", "B"),
    ("f209r", 21, 19, 217, 3925, 2085, "7o 8 S", "flourished-f", "H"),
    ("f158r", 9, 22, 164, 3605, 1183, "S 8", "F", "q"),
    ("f158r", 17, 18, 164, 3365, 1902, "X S", "F", "Q r W"),
    ("f161r", 3, 8, 167, 3040, 619, "4 X P L", "F", "r 8 X"),
]


def line(folio, n):
    with (BASE / folio / "lines.tsv").open() as source:
        return next(row["signs"].split() for row in csv.DictReader(source, delimiter="\t")
                    if int(row["line"]) == n)


def sheet(folder):
    from PIL import Image, ImageDraw
    folder.mkdir(exist_ok=True, parents=True)
    out = Image.new("L", (480, 416), 255)
    draw = ImageDraw.Draw(out)
    for j, (f, n, i, view, x, y, *_) in enumerate(SITES):
        ark = "btv1b9063927n" if view == 217 else "btv1b90639282"
        url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{view}/full/pct:50/0/default.jpg"
        path = folder / f"{view}.jpg"
        if not path.exists():
            subprocess.run(["curl", "-fsSL", "--retry", "2", url, "-o", str(path)], check=True)
        a, b = 160*(j % 3), 208*(j // 3)
        with Image.open(path) as page:
            out.paste(page.crop((x-40, y-46, x+40, y+46)).resize((160, 184)), (a, b))
        draw.text((a+40, b+186), f"{f}.{n}.{i}", fill=0)
    out.save(folder / "fois.png")


if __name__ == "__main__":
    for f, n, i, _, _, _, left, label, right in SITES:
        start = i - 1 - len(left.split())
        frame = left.split() + [label] + right.split()
        assert line(f, n)[start:start+len(frame)] == frame, (f, n, i)
    assert line("f207r", 13)[8:12] == "b P ^ S".split()
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))
    print("Three proposed fois sites, three s controls and spelled-out fois checked")
