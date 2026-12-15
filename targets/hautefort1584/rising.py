"""Compare the strokes above diamonds in both hands at half scale."""
from pathlib import Path
import sys

from PIL import Image, ImageDraw

from arches import PAGES
from code_context import KEYS, streams
from f161r.stems import POINTS, height
from f160v.diamonds import POINTS as SHORT


def sites(signs):
    for page, (v, a, b, limit, coords) in PAGES.items():
        labels = [loc for loc, s in signs.items()
                  if loc[0] == page and int(loc[1]) <= limit and s in ("^", "^!", "arch")]
        for loc, (x, y) in zip(labels, coords, strict=True):
            if signs[loc] != "arch":
                yield loc, v, a+2*x, b+2*y
    yield ("f207v", "11", 5), 216, 860, 1850
    yield ("f208v", "11", 21), 217, 1664, 1825
    labels = [loc for loc, s in signs.items()
              if loc[0] in ("f158v", "f161r", "f161r-end") and s == "^"]
    labels.sort(key=lambda loc: (loc[0][:5], int(loc[1]), loc[2]))
    for loc, (v, n, x, y) in zip(labels, POINTS, strict=True):
        assert int(loc[1]) == n
        yield loc, v, x, y
    for v, n, k, x, y in SHORT[:9]:
        page = {165: "f158v", 166: "f160r", 167: "f160v-end" if n >= 16 else "f160v"}[v]
        yield (page, f"{n:02}", k), v, x, y


def coverage(tile, fraction):
    low, high = tile.getextrema()
    threshold = high - fraction * (high - low)
    return sum(any(tile.getpixel((x, y)) < threshold for x in range(23, 46))
               for y in range(28, 49))


def main(folder):
    signs = {loc: s for _, loc, s in streams()}
    pages = {v: Image.open(folder / f"{v}.jpg").convert("L")
             for v in (165, 166, 167, 215, 216, 217)}
    sheet = Image.new("L", (8*125, 8*128), 255)
    draw = ImageDraw.Draw(sheet)
    assert KEYS[1]["^!"] == "g" and KEYS[0]["^"] == "i"
    for i, (loc, view, x, y) in enumerate(sites(signs)):
        tile = pages[view].crop((x-24, y-64, x+25, y+24))
        counts = [coverage(tile, f) for f in (.25, .35, .45)]
        heights = [height(tile, f) for f in (.25, .35, .45)]
        label = ".".join(map(str, loc))
        print(label, signs[loc], *counts, "/", *heights)
        a, b = i%8*125, i//8*128
        sheet.paste(tile, (a+28, b))
        draw.text((a, b+90), label, fill=0)
        draw.text((a, b+105), str(counts), fill=0)
    sheet.save(folder / "rising.png")
    for page, n, k, other, j, before, after in [
            ("f158v", "05", 27, "f207v", 5, 4, 1),
            ("f161r", "05", 26, "f208v", 21, 7, 1)]:
        assert signs[page, n, k] == "^" and signs[other, "11", j] == "^!"
        first = [KEYS[0][signs[page, n, k+t]] for t in range(-before, after+1)]
        second = [KEYS[1][signs[other, "11", j+t]] for t in range(-before, after+1)]
        print(page, "".join(first), other, "".join(second))
        first[before] = "g"
        assert first == second


if __name__ == "__main__":
    main(Path(sys.argv[1]))
