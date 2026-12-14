"""Look up position 71 on the recto, then test the two candidate labels."""
from collections import Counter
import re
import sys

from capacity_check import pattern_at, sign_evidence
from date_scan import dates
from replay import rows
from stem_scan import cv, np, peaks_for, SHIFTS


def search(page, center, bounds, sizes, sigmas, targets, radius):
    cx0, cy0 = center
    left, top, right, bottom = bounds
    for side in ("whole", "left", "right"):
        first, both = Counter(), 0
        for sigma in sigmas:
            ink = cv.GaussianBlur(page, (0, 0), sigma) if sigma else page
            for width, height in sizes:
                for dx, dy in SHIFTS:
                    x, y = cx0 + dx, cy0 + dy
                    lo = x if side == "right" else x-width
                    hi = x if side == "left" else x+width
                    template = ink[y-height:y+height, lo:hi]
                    peaks = peaks_for(template, ink[top:bottom, left:right], 6)
                    hits = []
                    for score, u, v in peaks:
                        a, b = u+left, v+top
                        if abs(a-cx0) < 26 and abs(b-cy0) < 18:
                            continue
                        hits.append((score, a, b))
                    if side == "whole" and width == sizes[1][0] and dx == dy == 0:
                        print(sigma, hits[:2])
                    labels = [next((pos for pos, cx, cy in targets
                                    if abs(a-cx) <= radius[0] and abs(b-cy) <= radius[1]), "other")
                              for _, a, b in hits[:2]]
                    first[labels[0]] += 1
                    both += set(labels) == {15, 79}
        print(side, "first", first, "both in top two", both)


def calendar():
    signs = " ".join(r["reviewed_groups"] for r in rows("decipherment.tsv")).split()
    assert [signs[i-1] for i in (15, 79, 71)] == ["13", "13", "63"]
    train = [w for w in rows("word_alignment.tsv")
             if int(w["first"]) > 96 and int(w["first"]) not in (193, 245, 297, 321, 460, 575)]
    train = [w for w in train if w["status"] == "read"]
    print("training", len(train))
    key = sign_evidence(signs, train)
    print("outside values", dict(key["13"]), dict(key["63"]))
    for label in ("63", "13"):
        trial = signs.copy()
        trial[70] = label
        mask = pattern_at(trial, key, 1, len(signs))[0]
        print(label, mask[59:73])
        for day, month, phrase in dates():
            # Lookahead includes overlapping starts. Do not set the right boundary.
            regex = "(?=" + "".join("[" + c + "?]" for c in phrase) + ")"
            for m in re.finditer(regex, mask):
                print(m.start()+1, m.start()+len(phrase), day, month, phrase)


if __name__ == "__main__":
    print("OpenCV", cv.__version__, "NumPy", np.__version__)
    paper = 255 - cv.rotate(cv.imread(sys.argv[1], 0), cv.ROTATE_90_COUNTERCLOCKWISE)
    color = 255 - cv.imread(sys.argv[2], 0)
    assert paper.shape == (1700, 1100) and color.shape == (796, 566)
    print("print")
    search(paper, (778, 665), (310, 480, 1020, 1370),
           ((15, 13), (17, 15), (19, 17)), (0, 1, 1.6),
           ((15, 895, 558), (79, 389, 701)), (12, 7))
    print("color")
    search(color, (384, 244), (63, 143, 539, 734),
           ((9, 9), (11, 10), (13, 11)), (0, .5, .9),
           ((15, 466, 169), (79, 113, 269)), (8, 5))
    calendar()
