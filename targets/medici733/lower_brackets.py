"""Check a lower dot pair and the orientation of the sign immediately above it."""

import argparse
import csv
from collections import Counter
from itertools import product
from pathlib import Path

from crossing_controls import registered
from last_line import transcription
from upper_dots import contrast_test, dots


def shape(images, point, margin, dx=0, dy=0):
    x, y = point
    front = images[0][y - 36 : y - 5, x - 15 : x + 16]
    back = images[1][y - 36 + dy : y - 5 + dy, x - 15 + dx : x + 16 + dx]
    assert front.shape == (31, 31)
    ink = (front < 130) & (front + margin < back)

    def arm(start, stop):
        return max(
            (int(ink[i : i + 3].any(axis=0).sum()), i)
            for i in range(start + 36, stop + 36)
        )

    top, first = arm(-34, -21)
    bottom, last = arm(-18, -9)

    def side(start, stop):
        return max(
            float(ink[first + 2 : last, i : i + 4].any(axis=1).mean())
            for i in range(start + 15, stop + 15)
        )

    return top, bottom, side(-13, -3), side(1, 10)


def fits(top, bottom, left, right):
    return min(top, bottom) >= 12 and right >= 0.8 and right - left >= 0.25


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", type=Path)
    args = parser.parse_args()
    pages = dict(registered(args.scans))
    compare = contrast_test({face: pair[0] for face, pair in pages.items()})
    rows = list(transcription())
    refs = {r[2]: r for r in rows}
    focus = {"v9.13", "v10.25", "r5.10", "r8.7", "r4.20", "v4.6"}
    for cutoff in (96, 106, 116):
        counts = Counter()
        for r in rows:
            face, ref = r[0], r[2]
            centers = {
                pair
                for offset in (42, 48, 54)
                for pair in dots(
                    pages[face][0], (*r[:4], str(int(r[4]) + offset)), cutoff
                )
            }
            for pair in sorted(centers):
                evidence = [compare(face, *pt) for pt in pair]
                positive = all(c[1] > 0 for c in evidence)
                measurements = [shape(pages[face], pair[0], m) for m in (0, 10, 20)]
                category = (
                    "open" if r[5] == "?" else "bracket" if r[5] == "r7.33" else "other"
                )
                counts[category, "pairs"] += 1
                if positive:
                    counts[category, "positive"] += 1
                passed = []
                for margin, measurement in zip((0, 10, 20), measurements):
                    if positive and fits(*measurement):
                        counts[category, margin] += 1
                        passed.append(margin)
                if positive:
                    shifts = sum(
                        fits(*shape(pages[face], pair[0], 10, dx, dy))
                        for dx, dy in product(range(-2, 3), repeat=2)
                    )
                    if shifts:
                        print("shifts", cutoff, ref, r[5], shifts)
                if ref in focus or passed:
                    print(
                        cutoff,
                        ref,
                        r[5],
                        pair,
                        evidence,
                        passed,
                        [tuple(round(v, 3) for v in s) for s in measurements],
                    )
        print(cutoff, counts)
    if args.trial:
        with args.trial.open("x", encoding="utf8", newline="") as out:
            writer = csv.writer(out, delimiter="\t", lineterminator="\n")
            for r in rows:
                if r[2] == "v10.25":
                    assert r[5] == "?"
                    r = (
                        *r[:5],
                        *refs["r7.33"][5:8],
                        *r[8:10],
                        "Trial only, see lower_brackets.py",
                    )
                writer.writerow(r)


if __name__ == "__main__":
    main()
