"""Check followers of the squared loop and compare the two surfaces at r7.9."""
import argparse
import re
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from sign_stream import components, stream


def qu_examples(text):
    from letter_trial.run import normalize

    letters = normalize(text)
    middle = Counter(m[1] for m in re.finditer(r"(?=qu(.)qu)", letters))
    print(len(letters), "letters;", letters.count("qu"), "qu;", dict(sorted(middle.items())))


def followers():
    parts = components(latest=True)
    targets = Counter()
    marks = Counter()
    pairs = Counter()
    for row in stream(latest=True).values():
        for i, (position, sign) in enumerate(row):
            if sign == "v2.21":
                following = row[i + 1] if i + 1 < len(row) else (None, "?")
                print(position, following[0], parts.get(following[1], ("?", "?")))
                base, mark = parts.get(following[1], ("?", "?"))
                targets[base] += 1
                marks[mark] += 1
        for (_, first), (_, second) in zip(row, row[1:]):
            if first in parts and second in parts:
                pairs[parts[first][0], parts[second][0]] += 1
    print("Successor bases:", dict(targets))
    print("Successor marks:", dict(marks))
    print("All known pairs ending in a right-terminal bar:",
          sum(n for (_, b), n in pairs.items() if b == "right_terminal_bar"))
    print("All known within-line pairs:", sum(pairs.values()))


def compare_scans(scans):
    from PIL import Image
    from inspect_signs import OPPOSITE, SCANS

    with Image.open(scans / SCANS["r"]) as r, Image.open(scans / SCANS["v"]) as v:
        if r.size != (1272, 1778) or v.size != r.size:
            raise ValueError("Use the original 1272 × 1778 scans")
        images = {"r": r.convert("L"), "v": v.convert("L")}
    boxes = {
        "r": {"r7.8 overbar": (326, 563, 344, 572), "r7.9 cap": (343, 572, 357, 579),
              "r7.9 slant": (344, 594, 353, 608), "r7.10 bar": (361, 582, 376, 595),
              "r7.10 upright": (373, 572, 381, 596)},
        "v": {"v7.20 cups": (818, 585, 840, 592), "v7.20 ticks": (814, 557, 830, 575),
              "v7.21 horizontal": (819, 580, 851, 584), "v7.21 underline": (825, 593, 845, 599)}
    }
    print("Region, pixels 26+ levels darker on named face, pixels 26+ levels darker on reverse")
    for face, reverse in (("r", "v"), ("v", "r")):
        front = images[face]
        back = images[reverse].transform(front.size, Image.Transform.AFFINE,
                                         OPPOSITE[face], Image.Resampling.BILINEAR)
        for label, (left, top, right, bottom) in boxes[face].items():
            differences = [back.getpixel((x, y)) - front.getpixel((x, y))
                           for x in range(left, right) for y in range(top, bottom)]
            print(label, sum(d >= 26 for d in differences), sum(d <= -26 for d in differences))
    print("Darkest to lightest on v7.21 horizontal at y582, x818–852:",
          min(images["v"].getpixel((x, 582)) for x in range(818, 853)),
          max(images["v"].getpixel((x, 582)) for x in range(818, 853)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scans", type=Path, help="directory containing both native JPEGs")
    parser.add_argument("--storia", type=Path, help="Liber Liber ZIP of Guicciardini's Storia d’Italia")
    parser.add_argument("--machiavelli", type=Path, help="UTF-8 Gutenberg 56498 used in the letter trial")
    args = parser.parse_args()
    followers()
    if args.scans:
        compare_scans(args.scans)
    if args.storia:
        with ZipFile(args.storia) as archive:
            text = archive.read("storia_d.txt").decode("cp1252")
        qu_examples(text[text.index("Io ho deliberato"):])
    if args.machiavelli:
        text = re.split(r"\*\*\* (?:START|END) OF .*?\*\*\*", args.machiavelli.read_text(encoding="utf-8"), flags=re.I)[1]
        qu_examples(text[text.index("La favola"):])
