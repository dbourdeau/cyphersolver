"""Check B14 on the native S 995 image, then test the five letter classes."""

import argparse
from hashlib import sha256
from itertools import product
from pathlib import Path
from statistics import median
import sys

from opening_check import allowed, words
from replay_frame04 import DIRECTORY, read_tsv

# Base of the vertical at the right of each lower-right corner, not the point.
anchors = [
    ("B01 meine i", 1378, 762),
    ("B01 reise i", 1434, 765),
    ("B01 reise s", 1442, 765),
    ("B11 reise i", 1641, 1018),
    ("B11 reise s", 1649, 1018),
    ("B11 wasser 3", 1726, 1021),
    ("B11 wasser 4", 1735, 1021),
    ("B20 vorwissen 5", 1489, 1239),
    ("B20 vorwissen 6", 1498, 1239),
    ("B20 vorwissen 7", 1506, 1240),
    ("B15 22.9", 1463, 1112),
    ("B15 22.10", 1471, 1112),
    ("B14 59.4", 1367, 1081),
    ("B06 54.1", 1709, 901),
    ("B13 78.1", 1511, 1062),
]


def measure(path):
    from PIL import Image

    digest = sha256(path.read_bytes()).hexdigest()
    if digest != "6ef037af3d003981a157683fe481597ea16c60876179e9089f96dba2395b3b04":
        raise ValueError(f"Different frame or image encoding: {digest}")
    im = Image.open(path).convert("L")

    # Middle three rows of each box, across the walls and interior.
    for label, x, y in [
        ("22.1", 1392, 1105), ("22.8", 1454, 1108), ("22.11", 1478, 1109),
        ("Grol o", 1676, 1345), ("kommen o", 1281, 1390),
    ]:
        print(label, [sum(im.getpixel((i, j)) for j in range(y - 1, y + 2)) // 3
                      for i in range(x - 3, x + 4)])

    def darkness(x, y):
        bg = median(
            im.getpixel((x - i, y - j)) for i in range(3, 6) for j in range(9, 12)
        )
        return bg - min(
            im.getpixel((x - i, y - j)) for i in range(3, 6) for j in range(3, 6)
        )

    for label, x, y in anchors:
        values = [darkness(x + i, y + j) for i, j in product((-1, 0, 1), repeat=2)]
        print(label, darkness(x, y), (min(values), max(values)))

    centres(
        im,
        [
            ("B02", 1541, 788),
            ("B13a", 1309, 1050),
            ("B13b", 1801, 1073),
            ("B16", 1466, 1132),
            ("B21", 1654, 1268),
            ("P09", 1737, 1531),
            ("P12", 1887, 1572),
        ],
    )


def check_sibling(path):
    from PIL import Image

    digest = sha256(path.read_bytes()).hexdigest()
    if digest != "3acdcd2c61e7b6784a809fb2c34c1deabe5f98561543c9da45ba6d672e207fd4":
        raise ValueError(f"Different sibling frame or encoding: {digest}")
    centres(Image.open(path).convert("L"), [("1609 group 39", 1892, 1162)])


def centres(im, rows):
    for name, x, y in rows:

        def patch(radius):
            return [
                im.getpixel((x + i, y + j))
                for i, j in product(range(-radius, radius + 1), repeat=2)
            ]

        print(name, "centre contrast", median(patch(6)) - min(patch(1)))


def candidates():
    signs = read_tsv("frame04-samples.tsv")[58]["signs"].split()
    assert [t[0] for t in signs] == list("∪]□┘┌")
    old = "∪? ]? □? ┘0 ┌?".split()
    for label, tokens, dots in [
        ("original reading", old, True),
        ("revised", signs, True),
        ("shapes only", signs, False),
    ]:
        opts = ["".join(v) for v in product(*(allowed(t, dots) for t in tokens))]
        print(
            label,
            len(opts),
            sorted(w for w in opts if w in words),
        )
    return opts


def rank(opts):
    sys.path.insert(0, str(DIRECTORY.parent.parent))
    from lang import lm, corpora
    from collections import Counter

    m = lm.load("de-1500s")
    specs, _ = lm.registry()
    source = lm.norm(corpora.text(specs["de-1500s"]["sources"]), "early")
    print("normalised characters", len(source))
    start = Counter(
        w for w in source.split() if w.startswith(("freit", "frost", "prosa"))
    )
    print(start)
    for word in ("freit", "frost", "prosa"):
        print("der", word, (" " + source + " ").count(" der " + word + " "))
    samples = read_tsv("frame04-samples.tsv")
    for row, w in zip(samples[:2], ("meine", "reise")):
        pool = [
            "".join(v)
            for v in product(*(allowed(t, False) for t in row["signs"].split()))
        ]
        scores = sorted(
            ((m.per_char(lm.norm(v, "early")), v) for v in pool), reverse=True
        )
        print(
            "control",
            w,
            "rank",
            [v for _, v in scores].index(w) + 1,
            "of",
            len(pool),
            "best",
            scores[0][1],
        )
    for form in ("{}", "der {}", "der {} der es"):
        scores = sorted(
            ((m.per_char(lm.norm(form.format(w), "early")), w) for w in opts),
            reverse=True,
        )
        print(form, "top", [w for score, w in scores[:5]])
        print([(w, k) for k, (_, w) in enumerate(scores, 1) if w in words])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--frame", type=Path)
    parser.add_argument("--sibling", type=Path)
    parser.add_argument("--model", action="store_true")
    args = parser.parse_args()
    if args.frame:
        measure(args.frame)
    if args.sibling:
        check_sibling(args.sibling)
    opts = candidates()
    if args.model:
        rank(opts)
