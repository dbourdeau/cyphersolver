"""Test a repeated word sign against unsegmented slip text and two BnF details."""
from collections import Counter
from itertools import combinations
import sys

from compare_block import HERE, normalize

SITES = {"F3.8": (0, 365, 187), "2.22": (1, 941, 105), "4.30": (1, 1244, 206)}


def slip_test():
    source = (HERE / "slip_fr.txt").read_text(encoding="utf-8")
    text = normalize(source[source.index("Les principaux"):source.index("du Roy.")+7])
    # Each window runs between read anchors. A group must emit at least
    # one letter, but no word boundaries or fixed emission lengths are given.
    windows = {"F3.8": ("catholique&", "resolu", 2, 0),
               "2.22": ("encores", "ensoit", 1, 0),
               "4.30": ("secoursquelo", "veullent", 3, 1)}
    possible = {}
    for site, (left, right, size, index) in windows.items():
        assert text.count(left) == text.count(right) == 1
        gap = text.split(left)[1].split(right)[0]
        options = {}
        for cuts in combinations(range(1, len(gap)), size-1):
            parts = tuple(gap[a:b] for a, b in zip((0,)+cuts, cuts+(len(gap),)))
            options.setdefault(parts[index], []).append(parts)
        possible[site] = set(options)
        print(site, gap, "partitions", sum(map(len, options.values())))
    for sites in combinations(possible, 2):
        print(sites, sorted(set.intersection(*(possible[s] for s in sites))))
    shared = set.intersection(*possible.values())
    print("all", sorted(shared))
    assert shared == {"quil"}


def scan(paths):
    import cv2 as cv
    import numpy as np
    pages = [255-cv.imread(path, 0) for path in paths]
    assert [a.shape for a in pages] == [(286, 1384), (361, 1432)]
    print(cv.__version__, np.__version__)
    for name, (source, x, y) in SITES.items():
        ranks = Counter()
        for sigma in (0, 1, 2):
            images = [cv.GaussianBlur(a, (0, 0), sigma) if sigma else a for a in pages]
            for w, h in ((14, 20), (16, 22), (18, 24)):
                t = images[source][y-h:y+h, x-w:x+w]
                peaks = []
                for page, image in enumerate(images):
                    for factor in (.8, 1, 1.2, 1.4):
                        crop = cv.resize(t, None, fx=factor, fy=factor)
                        dy, dx = crop.shape
                        s = cv.matchTemplate(image, crop, cv.TM_CCOEFF_NORMED)
                        maxima = cv.dilate(s, np.ones((15, 15), np.uint8))
                        for j, i in zip(*np.where((s == maxima) & (s > .39))):
                            peaks.append((float(s[j, i]), page, int(i+dx//2), int(j+dy//2)))
                kept = []
                for score, p, u, v in sorted(peaks, reverse=True):
                    if any(p == q and abs(a-u) < 17 and abs(b-v) < 20 for _, q, a, b in kept):
                        continue
                    kept.append((round(score, 4), p, u, v))
                assert kept[0][1:] == (source, x, y)
                if not sigma and w == 16:
                    print(name, "after self", kept[1:5])
                for other, (q, a, b) in SITES.items():
                    if other == name:
                        continue
                    rank = next((i for i, (_, p, u, v) in enumerate(kept)
                                 if p == q and abs(u-a) <= 8 and abs(v-b) <= 8), None)
                    ranks[other, rank] += 1
        print(name, ranks)


if __name__ == "__main__":
    slip_test()
    if len(sys.argv) > 1:
        scan(sys.argv[1:])
