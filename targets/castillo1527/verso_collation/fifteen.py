"""Compare 15 and 45 across faces on the two OpenEdition PNG plates."""

import argparse
import csv
import re
from hashlib import sha256
from itertools import product
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
DIGESTS = (
    "479c716d5ccdb4f1312fa2da930b7c3d2b5dc649bbe624fcfdb8b6fb35b0a7b7",
    "f17fff48f34d47faf243b5491949ea8f38dd623cdf6b8f0bb9766ba1cc45c567",
)
# Pixel centres, in manuscript order within each face.
RECTO = [
    (165, 187),
    (192, 251),
    (208, 250),
    (247, 272),
    (312, 315),
    (375, 318),
    (266, 340),
    (274, 364),
    (449, 408),
    (350, 451),
    (369, 452),
    (421, 501),
    (322, 629),
]
VERSO = [
    (171, 58),
    (140, 77),
    (171, 98),
    (247, 140),
    (225, 226),
    (247, 224),
    (69, 277),
    (356, 263),
    (274, 285),
    (118, 338),
]


def similarity(a, b, w, n, dx=0, dy=0):
    """Best cosine similarity to the reference b within n pixels in each axis."""
    a = a[12 - w + dy : 13 + w + dy, 12 - w + dx : 13 + w + dx]
    b = np.lib.stride_tricks.sliding_window_view(b, (2 * w + 1, 2 * w + 1))
    b = b[12 - w - n : 13 - w + n, 12 - w - n : 13 - w + n]
    return np.max(
        (b * a).sum(axis=(-1, -2)) / np.sqrt((a * a).sum() * (b * b).sum(axis=(-1, -2)))
    )


def margin(matches):
    return np.mean([score for score, s in matches if s == "15"]) - np.mean(
        [score for score, s in matches if s == "45"]
    )


def bar(crop, threshold):
    # Longest uninterrupted dark run across the central nine rows.
    ink = crop[8:17, 4:21] > 235 - threshold
    return max(
        (len(m[0]) for row in ink for m in re.finditer(b"\x01+", row.tobytes())),
        default=0,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "plates", type=Path, nargs=2, help="recto and verso in that order"
    )
    crops = []
    for path, coords, digest in zip(
        parser.parse_args().plates, (RECTO, VERSO), DIGESTS, strict=True
    ):
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Unexpected plate: {path}")
        im = Image.open(path).convert("L")
        crops.extend(
            [
                np.maximum(
                    235.0 - np.asarray(im.crop((x - 12, y - 12, x + 13, y + 13))), 0
                )
                for x, y in coords
            ]
        )
    with (HERE.parent / "decipherment.tsv").open(encoding="utf-8") as f:
        labels = [
            (line["folio_line"] + "." + str(j), x)
            for line in csv.DictReader(f, delimiter="\t")
            for j, x in enumerate(line["reviewed_groups"].split(), 1)
            if x in ("15", "45")
        ]
    assert len(labels) == len(crops) and labels[-1][0] == "179v.14.4"
    assert sum(line.startswith("179r") for line, _ in labels) == len(RECTO)

    def scores(i, w, n, dx=0, dy=0):
        # Never include the disputed group as a reference, even for recto tests.
        return [
            (similarity(crops[i], crops[j], w, n, dx, dy), s)
            for j, (_, s) in enumerate(labels[:-1])
            if (i < len(RECTO)) != (j < len(RECTO))
        ]

    target = len(labels) - 1
    for w, n in [(8, 2), (7, 2), (9, 2), (8, 1), (8, 3)]:
        misses = []
        for i, (line, label) in enumerate(labels[:-1]):
            diff = margin(scores(i, w, n))
            if (diff if label == "15" else -diff) <= 0:
                misses.append(line)
            if (w, n) == (8, 2):
                print(line, label, f"{diff:+.3f}")
        refs = scores(target, w, n)
        reduced = [margin(refs[:j] + refs[j + 1 :]) for j in range(len(refs))]
        print(
            "width",
            2 * w + 1,
            "shift",
            n,
            "misses",
            misses,
            "target",
            round(float(margin(refs)), 3),
            "min dropping one",
            round(float(min(reduced)), 3),
        )
    for threshold in range(100, 221, 10):
        runs = [bar(c, threshold) for c in crops]
        longest = max(
            x for x, (_, k) in zip(runs[:-1], labels[:-1], strict=True) if k == "15"
        )
        shortest = min(
            x for x, (_, k) in zip(runs[:-1], labels[:-1], strict=True) if k == "45"
        )
        print(
            "cutoff", threshold, "max15", longest, "target", runs[-1], "min45", shortest
        )
    for dx, dy in product(range(-1, 2), repeat=2):
        print("offset", dx, dy, round(float(margin(scores(target, 8, 2, dx, dy))), 3))


if __name__ == "__main__":
    main()
