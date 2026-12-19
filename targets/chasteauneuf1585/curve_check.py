"""Compare the curve in jamais with a signs and two neighboring open signs."""
from collections import Counter
import sys

from compare_line2 import read_rows
from curl_check import peaks

# (detail index, center x, center y) in the same files as curl_check.py.
SITES = {
    "1.31": (1, 1338, 31), "2.14": (1, 605, 96), "1.15": (1, 656, 45),
    "F1.14": (0, 629, 80), "F2.24": (0, 1032, 144),
    "4.31": (1, 1290, 196), "4.29": (1, 1184, 218), "5.30": (1, 1358, 261),
    "F2.7": (0, 337, 129), "6.27": (1, 1231, 322), "1.7": (1, 262, 55),
}


def identify(peak):
    _, page, x, y = peak
    return next((ref for ref, (p, a, b) in SITES.items()
                 if page == p and abs(a-x) <= 8 and abs(b-y) <= 8), "other")


def main(paths):
    import cv2 as cv
    import numpy as np
    pages = [255-cv.imread(path, 0) for path in paths]
    assert [a.shape for a in pages] == [(286, 1384), (361, 1432)]
    print(cv.__version__, np.__version__)
    # Do not use any assignment at 1.31 in the control lookup.
    for filename, refs in (("foot.tsv", ("F1.14", "F2.24")),
                           ("november_values.tsv", ("1.15", "2.14"))):
        values = read_rows(filename, "values")
        for ref in refs:
            i, j = map(int, ref.lstrip("F").split("."))
            assert values[i][j-1] == "a"

    for site, (p, x, y) in SITES.items():
        small = site in {"F2.7", "1.7", "6.27"}
        sizes = ((11, 9), (13, 11), (15, 13)) if small else ((15, 15), (17, 17), (19, 19))
        offsets = [(0, 0)]
        if site in {"1.31", "2.14"}:
            offsets.extend([(1, 0), (-1, 0), (0, 1), (0, -1)])
        centered, shifted = Counter(), Counter()
        for sigma in (0, .65, 1.1):
            images = [cv.GaussianBlur(a, (0, 0), sigma) if sigma else a for a in pages]
            for w, h in sizes:
                for dx, dy in offsets:
                    u, v = x+dx, y+dy
                    results = peaks(images, images[p][v-h:v+h, u-w:u+w])
                    assert results[0][1:] == (p, u, v)
                    (shifted if dx or dy else centered)[identify(results[1])] += 1
                    if not sigma and (w, h) == sizes[1] and not (dx or dy):
                        print(site, results[1:4])
        print(site, "centered", dict(centered), "shifted", dict(shifted))


if __name__ == "__main__":
    main(sys.argv[1:])
