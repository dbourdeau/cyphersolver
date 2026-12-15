"""Locate the disputed stroke in the half-size BnF view 164."""
from pathlib import Path
import sys

import cv2 as cv

page = cv.imread(str(Path(sys.argv[1]) / "164.jpg"), cv.IMREAD_GRAYSCALE)
assert page.shape == (3446, 4397)
for x, y in [(2690, 2463), (3828, 882), (3336, 2441)]:
    for w, h in [(32, 29), (30, 26), (34, 31)]:
        sample = page[y-h:y+h, x-w:x+w]
        scores = cv.matchTemplate(page[350:2820, 2390:4110], sample, cv.TM_CCOEFF_NORMED)
        peaks = []
        for _ in range(4):
            _, value, _, (u, v) = cv.minMaxLoc(scores)
            peaks.append((round(value, 3), u+2390+w, v+350+h))
            scores[max(0, v-30):v+31, max(0, u-30):u+31] = -1
        print((x, y), sample.shape, peaks[1:])
