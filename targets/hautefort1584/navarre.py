"""Collect f on 160r and the six second-hand Navarre candidates."""
from pathlib import Path
import subprocess
import sys

from code_context import streams

# Centres at half size in BnF views, in sign-table order.
SITES = [
    ("f160r", "04", 24, 166, 3532, 1314),
    ("f160r", "09", 17, 166, 3280, 1873),
    ("f160r", "11", 20, 166, 3524, 2060),
    ("f160r", "12", 26, 166, 3826, 2132),
    ("f207r", "05", 21, 215, 3790, 1381),
    ("f207r", "20", 10, 215, 3436, 2526),
    ("f208r", "03", 10, 216, 2757, 1270),
    ("f208r", "16", 19, 216, 3096, 2272),
    ("f208r", "23", 20, 216, 3208, 2843),
    ("f208v", "02", 16, 217, 1344, 1101),
]


def compare():
    rows = list(streams())
    sites = []
    for i, (hand, loc, sign) in enumerate(rows):
        if (loc[0] == "f160r" and sign == "f") or (hand and sign == "&"):
            sites.append(loc)
            print(*loc, " ".join(r[2] for r in rows[i-5:i]), f"[{sign}]",
                  " ".join(r[2] for r in rows[i+1:i+5]))
    assert sites == [s[:3] for s in SITES]


def sheet(folder):
    from PIL import Image, ImageDraw

    folder.mkdir(parents=True, exist_ok=True)
    out = Image.new("L", (6*130, 2*170), 255)
    draw = ImageDraw.Draw(out)
    last = None
    for i, (folio, line, pos, view, x, y) in enumerate(SITES):
        if last != view:
            volume = "btv1b90639282" if view == 166 else "btv1b9063927n"
            url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{volume}/f{view}/full/pct:50/0/default.jpg"
            path = folder / f"{view}.jpg"
            if not path.exists():
                subprocess.run(["curl", "-fsSL", url, "-o", str(path)], check=True)
            page = Image.open(path).convert("L")
            last = view
        a, b = (130*i, 0) if i < 4 else (130*(i-4), 170)
        draw.text((a, b), f"{folio}.{line}.{pos}", fill=0)
        crop = page.crop((x-40, y-49, x+40, y+49))
        out.paste(crop.resize((120, 147)), (a, b+18))
    out.save(folder / "navarre.png")


if __name__ == "__main__":
    compare()
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))
