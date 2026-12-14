"""Compare 1 and 7 on K 259 image 90 without using any key files."""

import csv
import re
import sys
from hashlib import sha256
from pathlib import Path
from statistics import median

from PIL import Image

HERE = Path(__file__).resolve().parent
TEST = {(5, 2, 2), (13, 5, 3), (17, 10, 3)}


def labels():
    dpath = HERE / "../../kvant_90R-93L/r31_2026-12-09/transcription_90R_93L_D.tsv"
    merged = {int(s[3:5]): re.findall(r"\d+", s[6:]) for s in
              (HERE / "c90R-93L_merged.txt").read_text().splitlines() if s.startswith("90R")}
    with dpath.open() as f:
        other = list(csv.DictReader(f, delimiter="\t"))
    with (HERE / "figure_boxes.tsv").open() as f:
        for row in list(csv.reader(f, delimiter="\t"))[1:]:
            line, group, digit, x, y = map(int, row)
            ref = line, group, digit
            first = merged[line][group - 1]
            second = other[line - 1]["groups"].split()[group - 1]
            value = first[digit - 1]
            if ref in TEST:
                assert {value, second[digit - 1]} == {"1", "7"}
                value = "?"
            else:
                assert first == second and value in "17", (ref, first, second)
            yield ref, value, x, y


def width(im, x, y, fraction):
    # A thin horizontal stroke is darker than the paper both above and below.
    values = sorted(im.crop((x - 16, y - 30, x + 16, y + 30)).tobytes())
    gap = (median(values) - values[70]) * fraction
    a = im.load()
    return max(
        sum(a[i, j] + gap < min(a[i, j - 7], a[i, j + 7])
            for i in range(x - 16, x + 16))
        for j in range(y - 24, y + 5)
    )


def classify(scores, ref, score):
    centers = [median(s for pos, val, s in scores if pos[0] != ref[0] and val == c)
               for c in "17"]
    return "7" if 2 * score > sum(centers) else "1"


def main(path):
    if sha256(path.read_bytes()).hexdigest() != "c313322b105d348cbe08b3c76d9a839902bf90c91086de74c8a8230b788415c9":
        raise ValueError("Expected the original IIIF image")
    im = Image.open(path).convert("L")
    data = list(labels())
    if "--omit-90R03-g11" in sys.argv[2:]:
        data = [row for row in data if row[0] != (3, 11, 3)]
    assert {r for r, v, _, _ in data if v == "?"} == TEST
    votes = {ref: 0 for ref, _, _, _ in data}
    for fraction in (0.05, 0.10, 0.15, 0.20, 0.25, 0.30):
        scores = [(r, v, width(im, x, y, fraction)) for r, v, x, y in data]
        for digit in "17":
            subset = [(r, s) for r, v, s in scores if v == digit]
            missed = [r for r, s in subset if classify(scores, r, s) != digit]
            print(fraction, digit, len(subset) - len(missed), "/", len(subset), missed)
        for ref, value, x, y in data:
            variants = [width(im, x + dx, y + dy, fraction)
                        for dx, dy in ((0, 0), (-3, 0), (3, 0), (0, -3), (0, 3))]
            predictions = "".join(classify(scores, ref, s) for s in variants)
            votes[ref] += predictions.count("7")
            if value == "?":
                print(ref, variants, predictions)
    for v in ("1", "7", "?"):
        subset = [(votes[r], r) for r, label, _, _ in data if label == v]
        print(v, "all 30:", sum(count == 30 for count, _ in subset),
              "highest counts:", sorted(subset, reverse=True)[:5])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
