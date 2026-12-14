"""Check the word spanning 207v and 208r against the full letter and French lexicon."""

import gzip
import json
import re
import sys
from statistics import median

from code_context import BASE, KEYS, literal, streams

SITE = ("f207v", "25", 31)
# Centres on the half-size BnF view 216, in reading order within each label.
signs = {
    "f": [(963, 2842)],
    "2": [(1678, 2910)],
    "L": [(817, 2829), (1432, 2838), (1530, 2914), (826, 2974)],
    "S": [(1486, 2836), (942, 2978), (1600, 2987)],
    "F": [(1105, 2984)],
    "1": [(1314, 2843)],
    "8": [
        (1191, 2835),
        (851, 2906),
        (1071, 2906),
        (1482, 2915),
        (1972, 2913),
        (1553, 2985),
        (1961, 2974),
    ],
    "Q": [
        (1051, 2846),
        (1388, 2846),
        (925, 2922),
        (1176, 2926),
        (1725, 2924),
        (782, 2992),
        (1156, 3004),
        (1834, 3002),
    ],
}


def text_check():
    with gzip.open(BASE.parents[1] / "lang/lexicons/fr.json.gz") as src:
        print("French", [w for w in json.load(src) if re.fullmatch("e.tendre", w)])
    seq = [(loc, s) for hand, loc, s in streams() if hand == 1]
    positions, labels = map(list, zip(*seq))
    labels[positions.index(SITE)] = "?"
    for i in range(len(seq) - 5):
        part = labels[i : i + 8]
        if re.match("e.tend", literal(part, 1)):
            print(positions[i], part, literal(part, 1))
    controls = {
        s: [
            loc
            for loc, label in seq
            if label == s and loc[0] == "f207v" and int(loc[1]) >= 23 and loc != SITE
        ]
        for s in signs
    }
    assert set(signs) == {
        s
        for loc, s in seq
        if loc[0] == "f207v"
        and int(loc[1]) >= 23
        and KEYS[1].get(s) in ("n", "s", "e")
        and loc != SITE
    }
    return controls


def compare(path, controls):
    import cv2

    page = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if page.shape != (3401, 4821):
        raise ValueError("Expected Gallica view 216 at 50 percent")
    for label, coords in signs.items():
        for loc, (x, y) in zip(controls[label], coords, strict=True):
            sims = []
            for left in (1978, 1980, 1982):
                for right in (1996, 1998, 2000):
                    patch = page[2960:2992, left:right]
                    a, b = x + left - 1993, x + right - 1993
                    area = page[y - 24 : y + 24, a - 8 : b + 8]
                    sims.append(
                        float(
                            cv2.matchTemplate(area, patch, cv2.TM_CCOEFF_NORMED).max()
                        )
                    )
            print(
                label,
                loc,
                "median/min/max",
                *(round(v, 3) for v in (median(sims), min(sims), max(sims))),
            )


if __name__ == "__main__":
    controls = text_check()
    if len(sys.argv) == 2:
        compare(sys.argv[1], controls)
