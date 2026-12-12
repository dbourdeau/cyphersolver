"""Test both changes required by the proposed reading of 90R03."""
import csv
from pathlib import Path
import re
import sys

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
K = HERE / "../../kvant_90R-93L/r31_2026-12-09"


def samples():
    merged = {int(s[3:5]): re.findall(r"\d+", s[6:]) for s in
              (HERE / "c90R-93L_merged.txt").read_text().splitlines() if s.startswith("90R")}
    with (K / "transcription_90R_93L_D.tsv").open() as f:
        other = list(csv.DictReader(f, delimiter="\t"))
    for name in ("days90.tsv", "figure_boxes.tsv"):
        for row in (HERE / name).read_text().splitlines()[1:]:
            line, group, digit, x, y = map(int, row.split())
            if name == "figure_boxes.tsv" and (line > 8 or digit != 3 or (line, group) == (3, 11)):
                continue
            a = merged[line][group-1][digit-1]
            b = other[line-1]["groups"].split()[group-1][digit-1]
            if name == "figure_boxes.tsv" and a != "7":
                continue
            assert a == b and a in ("56" if digit == 1 else "78"), (row, a, b)
            yield line, group, digit, a, x, y


def feature(im, x, y, width, power):
    box = im.crop((x-width, y-45, x+width, y+31)).resize((12, 19), Image.Resampling.BOX)
    a = np.asarray(box, dtype=float).ravel()
    v = np.maximum(np.percentile(a, 90)-a, 0)**power
    return v / np.linalg.norm(v)


def compare(im, digit, choices, target):
    rows = [r for r in samples() if r[2] == digit]
    print("g", target, "class order", choices)
    labels = np.array(["?" if r[:2] == (3, target) else r[3] for r in rows])
    lines = np.array([r[0] for r in rows])
    print("controls", [(c, int(sum(labels == c))) for c in choices])
    rng = np.random.default_rng(90)
    pools = [np.flatnonzero((labels == c) & (lines != 3)) for c in choices]
    n = min(map(len, pools))
    draws = [np.array([rng.choice(pool, n, replace=False) for _ in range(1000)])
             for pool in pools]
    print("balanced sample size per class", n)
    for width in (16, 20, 24):
        for power in (.5, 1):
            scores = np.stack([feature(im, x, y, width, power) for *_, x, y in rows])
            sim = scores @ scores.T
            sim[lines[:, None] == lines] = -1
            best = np.stack([np.sort(sim[:, labels == c])[:, -3:].mean(axis=1)
                             for c in choices], axis=1)
            pred = np.array(list(choices))[best.argmax(axis=1)]
            correct = [int(sum((pred == c) & (labels == c))) for c in choices]
            # Shift the test crop alone, retaining the same reference samples.
            _, _, _, _, x, y = rows[labels.tolist().index("?")]
            calls = []
            for dx, dy in [(0, 0), (-3, 0), (3, 0), (0, -3), (0, 3), (7, 0)]:
                match = scores @ feature(im, x+dx, y+dy, width, power)
                means = [np.sort(match[(labels == c) & (lines != 3)])[-3:].mean()
                         for c in choices]
                calls.append(choices[np.argmax(means)])
            central = sim[labels == "?"][0]
            balanced = [np.sort(central[draw])[:, -3:].mean(axis=1) for draw in draws]
            print(width, power, correct, best[labels == "?"].round(3), "".join(calls),
                  "balanced calls for " + choices[1], int(sum(balanced[1] > balanced[0])))


def decode():
    with (K / "key_490_plus_30_provenance.tsv").open() as f:
        key = {r["code"]: r["value"] for r in csv.DictReader(f, delimiter="\t")}
    with (K / "transcription_90R_93L_D.tsv").open() as f:
        groups = list(csv.DictReader(f, delimiter="\t"))[2]["groups"].split()
    assert all(groups[i] == g for i, g in [(5, "555"), (9, "578"), (11, "649")])
    assert groups[10:13] == ["367", "649", "678"]
    for left in ["367", "368"]:
        for right in ["678", "578"]:
            groups[10], groups[12] = left, right
            print(left, right, "".join(key[g] for g in groups))


if __name__ == "__main__":
    image = Image.open(sys.argv[1]).convert("L")
    compare(image, 3, "78", 11)
    compare(image, 1, "56", 13)
    decode()
