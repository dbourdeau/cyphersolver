"""Compare the mark in d?l with local controls. Requires NumPy and Pillow."""
from collections import Counter
import csv
import re
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageDraw

DIGEST = "4d2d44a7a6b8f8dc8690a0483f9cf8489244c2348ec5aaba7b524c83d4ed0cb4"
# Line, class, approximate native x and y after clockwise rotation.
# First group after d (all direct digits). Then the remaining 1, 3, 7 and r on lines 8 and 9.
# Last three entries supplement the two r examples.
SITES = """
09 ? 844 790
02 1 905 420
04 1 884 513
06 1 870 619
02 3 463 441
02 3 751 423
05 3 769 575
08 3 1209 729
10 3 347 873
10 3 503 870
16 3 1133 1269
08 7 793 737
17 7 1221 1365
04 5 1050 510
06 5 811 625
13 5 691 1064
14 5 527 1137
08 7 730 737
08 7 957 727
08 7 1130 727
09 7 706 795
09 7 976 794
09 7 1118 790
09 7 1195 790
09 7 1360 786
08 1 382 747
08 1 1267 728
09 1 514 801
08 3 849 732
08 3 1020 727
09 3 783 790
09 3 1035 788
08 r 1057 727
09 r 1063 786
06 r 896 619
06 r 1033 617
05 r 800 575
"""


def evaluate(image, entries, radius, shift):
    # Compare a fixed central square to every shifted square of its neighbor.
    pixels = np.array(image.convert("L"), dtype=float)
    patches = []
    for _, _, x, y in entries:
        side = radius + shift
        region = pixels[y-side:y+side+1, x-side:x+side+1]
        width = 2*radius+1
        squares = np.lib.stride_tricks.sliding_window_view(region, (width, width))
        patches.append(squares.reshape(-1, width**2))
    a = np.array(patches)
    a -= a.mean(axis=2, keepdims=True)
    a /= np.linalg.norm(a, axis=2, keepdims=True)
    scores = (a[:, a.shape[1]//2] @ a.transpose(0, 2, 1)).max(axis=2).T
    scores = (scores + scores.T)/2
    np.fill_diagonal(scores, -np.inf)
    print("width", width, "shift", shift)
    for indices in (range(1, 17), range(1, len(entries))):
        report = Counter()
        for i in indices:
            j = max(indices, key=lambda k: scores[i, k])
            report[entries[i][1]+entries[j][1]] += 1
        print("actual then nearest", sorted(report.items()))
        for label in "1357r":
            options = [j for j in indices if entries[j][1] == label]
            if options:
                j = max(options, key=lambda k: scores[0, k])
                print(label, entries[j], round(scores[0, j], 3))


def main(path, output):
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    image = Image.open(path).transpose(Image.Transpose.ROTATE_270)
    entries = [(line, label, int(x), int(y))
               for line, label, x, y in map(str.split, SITES.strip().splitlines())]
    with Path(__file__).with_name("frame-24874.tsv").open(encoding="utf8") as stream:
        lines = {r["line"][1:]: r["signs"] for r in csv.DictReader(stream, delimiter="\t")}
    direct = Counter((line, digit) for line, text in lines.items()
                     for digit in re.findall(r"d([1357])(?![?])", text))
    assert direct == Counter((line, label) for line, label, _, _ in entries[1:17])
    assert lines["09"].count("d1?l") == 1
    out = Image.new("RGB", (900, 630), "white")
    draw = ImageDraw.Draw(out)
    for i, (line, label, x, y) in enumerate(entries):
        u, v = i % 6 * 150, i // 6 * 90
        out.paste(image.crop((x-34, y-16, x+34, y+16)).resize((136, 64)), (u, v))
        draw.text((u, v+64), f"L{line} {label} ({x},{y})", fill="black")
    out.save(output)
    for radius in (9, 12, 15):
        evaluate(image, entries, radius, 4)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
