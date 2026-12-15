"""Compare the star with spelled letters. Optionally make a BnF contact sheet."""
from pathlib import Path
import subprocess
import sys

from code_context import literal, streams

# BnF view and pixel centres at pct:50. Positions include slash dividers.
CENTRES = {
    ("f158r", "15", 3): (164, 2676, 1733),
    ("f158r", "18", 19): (164, 3532, 1972),
    ("f160r", "05", 3): (166, 2448, 1512),
    ("f161r-end", "19", 22): (167, 3657, 2083),
    ("f207r", "20", 7): (215, 3284, 2528),
    ("f208r", "03", 7): (216, 2611, 1264),
    ("f208r", "07", 23): (216, 3248, 1586),
    ("f208r", "16", 16): (216, 2956, 2276),
    ("f208r", "23", 17): (216, 3052, 2830),
    ("f208v", "02", 13): (217, 1208, 1110),
    ("f208v", "03", 11): (217, 1044, 1174),
}


def compare():
    data = {}
    seen = set()
    for hand, loc, sign in streams():
        data.setdefault((hand, loc[0]), []).append((loc, sign))
        if sign == "*":
            seen.add(loc)
    assert seen == set(CENTRES)
    left, right = set(), set()
    for (hand, _), rows in data.items():
        places, signs = zip(*rows)
        text = literal(["?" if s == "*" else s for s in signs], hand)
        for i, sign in enumerate(signs):
            if sign == "B" and text[i+1:i+3] == "le":
                start = i + 3
                print("left", places[i], text[start:start+12])
                for end in range(start+1, min(len(text), start+12)+1):
                    if text[start:end].isalpha():
                        left.add(text[start:end])
            if hand and sign == "&" and i >= 2 and text[i-2:i] == "de":
                end = i - 2
                print("right", places[i], text[max(0, end-12):end])
                for start in range(max(0, end-12), end):
                    if text[start:end].isalpha():
                        right.add(text[start:end])
    print("distinct fills", len(left), len(right), sorted(left & right))


def sheet(folder):
    from PIL import Image, ImageDraw

    folder.mkdir(parents=True, exist_ok=True)
    out = Image.new("L", (510, 6*104), 255)
    draw = ImageDraw.Draw(out)
    last = None
    for i, (loc, (view, x, y)) in enumerate(CENTRES.items()):
        if last != view:
            volume = "btv1b90639282" if view < 200 else "btv1b9063927n"
            url = f"https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{volume}/f{view}/full/pct:50/0/default.jpg"
            path = folder / f"{view}.jpg"
            if not path.exists():
                subprocess.run(["curl", "-fsSL", url, "-o", str(path)], check=True)
            page = Image.open(path).convert("L")
            last = view
        a, b = 255*(i % 2), 104*(i // 2)
        draw.text((a, b), ".".join(map(str, loc)), fill=0)
        out.paste(page.crop((x-125, y-42, x+125, y+42)), (a, b+16))
    out.save(folder / "stars.png")


if __name__ == "__main__":
    compare()
    if len(sys.argv) == 2:
        sheet(Path(sys.argv[1]))
