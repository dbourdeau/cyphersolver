"""Test 160v curl assignments without using any of the seven target images as examples."""
from collections import Counter
from pathlib import Path
import sys

import cv2 as cv
import numpy as np
from PIL import Image

from curls import LOWER, OPEN, inventory

TARGETS = OPEN | {(2, 21), (12, 12), (12, 21)}


def compare(sheet):
    sites = [(n, i) for n, i, _, _ in inventory()]
    assert len(TARGETS) == 7 and TARGETS <= set(sites) and TARGETS.isdisjoint(LOWER)
    with Image.open(sheet) as im:
        assert im.size == (990, 600)
        image = np.array(im.convert("L"))
    tiles = {}
    for j, site in enumerate(sites):
        x, y = 110*(j % 9), 150*(j // 9)
        tiles[site] = image[y:y+114, x:x+108]
    stable = set(sites)
    for radius in (34, 40, 46):
        controls = Counter()
        for site, tile in tiles.items():
            query = tile[57-radius:57+radius, 54-radius:54+radius]
            scores = sorted(
                ((float(cv.matchTemplate(other, query, cv.TM_CCOEFF_NORMED).max()), loc)
                 for loc, other in tiles.items() if loc not in TARGETS and loc[0] != site[0]),
                reverse=True)
            votes = "".join("D" if loc in LOWER else "S" for _, loc in scores[:3])
            if votes != "SSS":
                stable.discard(site)
            if site in TARGETS:
                lower = max(s for s, loc in scores if loc in LOWER)
                print(2*radius, site, votes, scores[0][1], "%.3f %.3f" % (scores[0][0], lower))
            else:
                actual = "D" if site in LOWER else "S"
                controls[actual, votes[0]] += 1
                if votes[0] != actual:
                    print("nearest disagreement", site, votes)
        print("nearest by reference and prediction", controls)
    print("all three neighbours S at every size", sorted(stable))
    print("targets missing", sorted(TARGETS-stable), "lower returns passing", sorted(LOWER & stable))


if __name__ == "__main__":
    compare(Path(sys.argv[1]))
