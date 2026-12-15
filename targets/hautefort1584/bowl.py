"""Check the initial at 208v.10 against other occurrences in the same hand."""
from collections import Counter
import csv
from itertools import product
from pathlib import Path
import sys

from code_context import BASE, literal

# Half-size BnF views. Points near the top of the descending stroke.
POINTS = {
    ("f207v", 23, 5): (216, 870, 2827),
    ("f208v", 10, 5): (217, 916, 1707),
    ("f208v", 17, 5): (217, 855, 2303),
    ("f209r", 21, 4): (217, 3088, 2050),
    ("f208v", 18, 23): (217, 1754, 2403),
    ("f209r", 18, 5): (217, 3120, 1825),
}


def check():
    lines, signs = {}, {}
    sites = {}
    for path in sorted(BASE.glob("f20*/lines.tsv")):
        with path.open(encoding="utf8") as src:
            for row in csv.DictReader(src, delimiter="\t"):
                name = path.parent.name, int(row["line"])
                seq = row["signs"].split()
                signs[name] = seq
                lines[name] = literal(seq, 1)
                for i, token in enumerate(seq, 1):
                    if token in {"bowl", "fork"}:
                        sites[name + (i,)] = token
    assert sites.keys() == POINTS.keys()
    common = None
    frames = {("f207v", 23, 5): (2, 4), ("f208v", 10, 5): (0, 6),
              ("f208v", 17, 5): (0, 3), ("f209r", 21, 4): (0, 3)}
    assert {site for site in sites if sites[site] == "bowl"} == frames.keys()
    witnesses = []
    assert list(sites.values()).count("fork") == 2
    for (folio, line, i), (left, right) in frames.items():
        assert sites[folio, line, i] == "bowl"
        frame = lines[folio, line][i-1-left:i+right]
        assert frame.count("?") == 1 and frame[left] == "?"
        if (folio, line) == ("f208v", 10):
            target = frame
            continue
        counts = Counter()
        for location, text in lines.items():
            if location == ("f208v", 10):
                continue
            for j in range(len(text)-len(frame)+1):
                match = text[j:j+len(frame)]
                if "?" not in match and frame.replace("?", match[left]) == match:
                    counts[match[left]] += 1
                    if match[left] == "f":
                        witnesses.append(signs[location][j+left])
                    print(frame, *location, j+1, match)
        common = set(counts) if common is None else common & set(counts)
    print("Common values", sorted(common), "at target", [target.replace("?", c) for c in sorted(common)])
    assert common == {"f"} and target == "?eniere"
    assert witnesses == ["b"] * 7
    return sites


def images(folder, sites):
    from PIL import Image, ImageDraw
    pages = {v: Image.open(folder / f"{v}.jpg").convert("L") for v in (216, 217)}
    sheet = Image.new("L", (720, 140), 255)
    draw = ImageDraw.Draw(sheet)
    for k, (site, (v, x, y)) in enumerate(POINTS.items()):
        page = pages[v]
        values = []
        for dx, dy, threshold in product(range(-2, 3), range(-2, 3), (130, 150, 170)):
            values.append(sum(any(page.getpixel((x+dx+i, y+dy+j)) < threshold
                                  for i in range(-4, 13)) for j in range(38)))
        print(site, sites[site], min(values), max(values))
        sheet.paste(page.crop((x-66, y-24, x+44, y+85)), (120*k, 0))
        draw.text((120*k, 115), ".".join(map(str, site)), fill=0)
    sheet.save(folder / "bowls.png")


if __name__ == "__main__":
    sites = check()
    if len(sys.argv) > 1:
        images(Path(sys.argv[1]), sites)
