"""Compare recto threes by distance between the right edges of consecutive bodies."""

from collections import defaultdict
from statistics import median
from itertools import pairwise
import sys

from PIL import Image, ImageDraw

from replay import rows

# Line, group, top, bottom, left, split, right in the catalogue JPEG.
# Half-open boxes for the preceding body and the 3. Omit punctuation.
BOXES = [
    (1, 4, 159, 175, 166, 177, 184),
    (1, 6, 159, 174, 222, 227, 236),
    (1, 14, 162, 179, 425, 435, 452),
    (1, 15, 163, 180, 460, 464, 472),
    (2, 20, 188, 206, 464, 476, 488),
    (4, 13, 236, 256, 375, 382, 394),
    (5, 2, 263, 282, 105, 110, 121),
    (5, 7, 262, 278, 209, 220, 240),
    (5, 17, 264, 284, 430, 449, 464),
    (7, 9, 307, 330, 308, 318, 346),
    (9, 16, 365, 388, 457, 475, 491),
    (10, 10, 390, 405, 325, 330, 344),
    (11, 1, 410, 435, 92, 101, 114),
    (11, 11, 411, 434, 321, 338, 360),
    (14, 2, 493, 514, 111, 116, 129),
    (15, 3, 518, 536, 139, 148, 162),
    (15, 11, 517, 538, 396, 400, 412),
    (16, 3, 541, 560, 136, 160, 174),
    (16, 8, 541, 559, 300, 305, 314),
    (17, 6, 564, 584, 213, 216, 229),
    (17, 13, 569, 591, 365, 391, 417),
    (18, 7, 593, 614, 252, 260, 272),
    (19, 9, 620, 642, 321, 350, 377),
    (20, 6, 647, 669, 267, 274, 284),
    (20, 10, 647, 671, 328, 363, 388),
]


def measure(image, cutoff, sheet=None, shift=0):
    lines = [
        r["reviewed_groups"].split()
        for r in rows("decipherment.tsv")
        if r["folio_line"].startswith("179r")
    ]
    expected = {
        (i, j)
        for i, line in enumerate(lines, 1)
        for j, s in enumerate(line, 1)
        if s.isdigit() and s.endswith("3") and (j > 1 or len(s) > 1)
    }
    assert expected == {(i, j) for i, j, *_ in BOXES}
    groups = defaultdict(list)
    for k, (i, j, t, b, left, m, r) in enumerate(BOXES):
        label = lines[i - 1][j - 1]
        kind = "pair" if len(label) > 1 else "target" if i == 11 else "single"
        ink = [
            x
            for x in range(left, r)
            if any(image.getpixel((x, y)) < cutoff for y in range(t, b))
        ]
        start, end = ink[0], ink[-1]
        gap = max(y - x - 1 for x, y in pairwise(ink))
        split = m + shift
        if split <= start:
            print("empty left box, retaining original split", i, j, cutoff, shift)
            split = m
        assert start < split <= end
        prev = max(x for x in ink if x < split)
        if kind != "single":
            groups[kind + " width"].append(end - start + 1)
            groups[kind + " gap"].append(gap)
        groups[kind].append(end - prev)
        if sheet:
            print(i, j, label, prev, end, end - prev, end - start + 1, gap)
            x, y = 210 * (k % 5), 102 * (k // 5)
            tile = image.crop((r - 60, t - 2, r + 5, t + 26)).convert("RGB")
            pen = ImageDraw.Draw(tile)
            for u in (prev, end):
                pen.point((u - r + 60, 1), "red")
                pen.point((u - r + 60, b - t + 2), "red")
            sheet.paste(tile.resize((195, 84), Image.Resampling.NEAREST), (x, y + 16))
            ImageDraw.Draw(sheet).text(
                (x, y), f"{i}.{j}  {label}  {end - prev}", fill="black"
            )
    if shift == 0:
        print(
            cutoff,
            [(name, len(g), min(g), median(g), max(g)) for name, g in groups.items()],
        )
    return groups


if __name__ == "__main__":
    source = Image.open(sys.argv[1]).convert("L")
    assert source.size == (566, 796)
    panel = Image.new("RGB", (1050, 510), "white")
    for threshold in (130, 150, 160, 175):
        for delta in (-1, 0, 1):
            g = measure(
                source,
                threshold,
                panel if threshold == 160 and not delta else None,
                delta,
            )
            print(
                "split",
                threshold,
                delta,
                max(g["pair"]),
                g["target"][0],
                sum(x >= g["target"][0] for x in g["single"]),
            )
    if len(sys.argv) > 2:
        panel.save(sys.argv[2])
