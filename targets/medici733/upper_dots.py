"""Check the side of the sheet bearing each of two spots over a Medici bar."""

import argparse
import csv
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from inspect_signs import OPPOSITE, SCANS
from last_line import transcription


def dots(page, row, cutoff):
    x, y = map(int, row[3:5])
    box = page[y - 40 : y - 2, x - 23 : x + 24]
    assert box.shape == (38, 47)
    stats = cv2.connectedComponentsWithStats((box < cutoff).astype("uint8"))[2][1:]
    points = [
        (int(a + x - 23 + w // 2), int(u + y - 40 + h // 2))
        for a, u, w, h, area in stats
        if 3 <= w <= 7
        and 3 <= h <= 7
        and 8 <= area <= 32
        and a
        and u
        and a + w < 47
        and u + h < 38
    ]
    for (i, j), (s, t) in product(points, repeat=2):
        if abs(s - i) <= 5 and 8 <= t - j <= 17 and max(abs(i - x), abs(s - x)) <= 15:
            yield (i, j), (s, t)


def contrast(page, x, y, k):
    pixels = np.sort(page[y - 5 : y + 6, x - 5 : x + 6], axis=None)
    assert pixels.size == 121
    return pixels[-18:].mean() - pixels[:k].mean()


def contrast_test(pages):
    @lru_cache(None)
    def compare(face, x, y):
        a, b, c, d, e, f = OPPOSITE[face]
        u, v = round(a * x + b * y + c), round(d * x + e * y + f)
        reverse = "r" if face == "v" else "v"
        values = [
            contrast(pages[face], x, y, k) - contrast(pages[reverse], u + dx, v + dy, k)
            for k, dx, dy in product((4, 8, 12), range(-2, 3), range(-2, 3))
        ]
        return tuple(round(float(z), 2) for z in (values[37], min(values), max(values)))

    return compare


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", type=Path)
    args = parser.parse_args()
    pages = {
        face: np.asarray(Image.open(args.scans / file).convert("L"), float)
        for face, file in SCANS.items()
    }
    rows = list(transcription())
    refs = {r[2]: r for r in rows}

    compare = contrast_test(pages)
    print("extra spot", compare("v", 770, 566))
    print("classified with upper dots", sum(r[7] == "dots_above" for r in rows))
    for cutoff in (96, 106, 116):
        screen = Counter()
        for r in rows:
            for pair in dots(pages[r[0]], r, cutoff):
                comparisons = [compare(r[0], *point) for point in pair]
                positive = all(z[1] > 0 for z in comparisons)
                category = (
                    "upper"
                    if r[7] == "dots_above"
                    else "unknown"
                    if r[7] == "?"
                    else "other"
                )
                screen[category, positive] += 1
                if positive or r[2] in {"v7.19", "v7.23", "r12.32"}:
                    x = sum(point[0] for point in pair) / 2
                    above = [
                        (a[2], a[7])
                        for a in rows
                        if a[0] == r[0]
                        and int(a[1]) + 1 == int(r[1])
                        and abs(int(a[3]) - x) <= 15
                    ]
                    print(cutoff, r[2], r[7], pair, comparisons, above)
        print(cutoff, screen)
    for exemplar in ("r17.6", "r18.14"):
        print(
            exemplar,
            [
                (r[2], rows[i - 1][5])
                for i, r in enumerate(rows)
                if r[5] == exemplar and r[:2] == rows[i - 1][:2]
            ],
        )
    if args.trial:
        with args.trial.open("x", encoding="utf8", newline="") as out:
            writer = csv.writer(out, delimiter="\t", lineterminator="\n")
            for row in rows:
                if row[2] in {"v7.19", "r12.32"}:
                    assert row[5] == ("?" if row[0] == "v" else "r18.14")
                    row = (
                        *row[:5],
                        *refs["r17.6"][5:8],
                        *row[8:10],
                        "Trial only, see upper_dots.py",
                    )
                writer.writerow(row)


if __name__ == "__main__":
    main()
