"""Find candidate pairs among the 218 gaps and test the low bar on three crosses."""

import argparse
import csv
from itertools import combinations, product
from pathlib import Path

import numpy as np

from crossing_controls import compare, registered
from last_line import transcription


def bars(row, pages, offset, dx, dy):
    front, back = pages[row[0]]
    x, y = int(row[3]), int(row[4]) + offset

    def width(top, bottom):
        a = front[y + top : y + bottom, x - 12 : x + 13]
        b = back[y + top + dy : y + bottom + dy, x - 12 + dx : x + 13 + dx]
        ink = (a < 130) & (a + 10 < b)
        return max(int(ink[i : i + 4].any(axis=0).sum()) for i in range(len(ink) - 3))

    return width(-7, 7), width(17, 31)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", type=Path)
    args = parser.parse_args()
    rows = list(transcription())
    pages = dict(registered(args.scans))
    index = {row[2]: i for i, row in enumerate(rows)}
    names = [row[2] for row in rows]
    labels = np.array([row[5] for row in rows])
    unknown = np.flatnonzero(labels == "?")
    assert len(unknown) == 218 and len(index) == len(rows) == 1104
    scores = (
        sum(compare(rows, pages, w, h) for h, w in [(52, 0.4), (66, 0.62), (44, 0)]) / 3
    )
    np.fill_diagonal(scores, -np.inf)
    best = scores[:, labels != "?"].max(axis=1)

    def margin(pair):
        i, j = pair
        return float(scores[i, j] - max(best[i], best[j]))

    pairs = sorted(combinations(unknown, 2), key=margin, reverse=True)
    print("pairs", len(pairs), "positive", sum(margin(p) > 0 for p in pairs))
    for i, j in pairs[:10]:
        print(
            names[i], names[j], round(float(scores[i, j]), 4), round(margin((i, j)), 4)
        )
    close = scores.argmax(axis=1)
    known = np.flatnonzero(labels != "?")
    mutual = [
        (i, j)
        for i in known
        if (j := close[i]) > i and labels[j] != "?" and close[j] == i
    ]
    print(
        "mutual classified pairs",
        len(mutual),
        "same family",
        sum(labels[i] == labels[j] for i, j in mutual),
        "same base",
        sum(rows[i][6] == rows[j][6] for i, j in mutual),
    )
    for ref in ("r21.20", "r15.24", "v2.12", "v10.20"):
        i = index[ref]
        print(
            ref,
            [
                (names[j], round(float(scores[i, j]), 4))
                for j in np.argsort(-scores[i])[:6]
            ],
        )
    for row in rows:
        if row[6] == "cross" or row[2] in {
            "r21.20",
            "r15.24",
            "v2.12",
            "v10.20",
            "r17.4",
            "v4.13",
        }:
            for offset in [0, 16] if row[2] in ("v10.20", "v10.21") else [0]:
                widths = [
                    bars(row, pages, offset, *shift)
                    for shift in product(range(-2, 3), repeat=2)
                ]
                print(row[2], offset, widths[12], tuple(map(min, zip(*widths))))
    if args.trial:
        with args.trial.open("x", encoding="utf8", newline="") as out:
            writer = csv.writer(out, delimiter="\t", lineterminator="\n")
            for row in rows:
                if row[2] in {"r15.24", "r21.20"}:
                    assert row[5] == "?"
                    row = (
                        *row[:5],
                        "r21.20",
                        "cross_with_lower_bar",
                        "curl",
                        *row[8:10],
                        "Trial only, see footed_cross.py",
                    )
                writer.writerow(row)


if __name__ == "__main__":
    main()
