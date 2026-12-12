"""Find recto neighbors of the two singletons in the proposed capacity."""
from hashlib import sha256
from pathlib import Path
import sys

from stem_scan import cv, np, peaks_for, SHIFTS


PRINT = {187: (571, 905, 596, 932), 299: (616, 1171, 644, 1199),
         190: (686, 908, 712, 940), 65: (565, 650, 592, 689)}
COLOR = {187: (240, 410, 259, 429), 299: (276, 594, 293, 616),
         190: (322, 412, 339, 433), 65: (233, 232, 249, 252)}


def holes(image, cutoff):
    n, _, stats, _ = cv.connectedComponentsWithStats(
        np.uint8(image >= cutoff), connectivity=8)
    h, w = image.shape
    return sorted(int(area) for x, y, width, height, area in stats[1:n]
                  if x and y and x + width < w and y + height < h)


def compare(page, boxes, sigmas, cutoffs):
    for pos, (l, t, r, b) in boxes.items():
        print("holes", pos, [holes(page[t:b, l:r], level) for level in cutoffs])
    for sigma in sigmas:
        ink = cv.GaussianBlur(255-page, (0, 0), sigma) if sigma else 255-page
        for src, dst in [(187, 299), (299, 187), (190, 65), (65, 190)]:
            l, t, r, b = boxes[src]
            x, y, u, v = boxes[dst]
            ranks = []
            for dx, dy in SHIFTS:
                template = ink[t+dy:b+dy, l+dx:r+dx]
                peaks = peaks_for(template, ink, 11)
                assert peaks[0][0] >= .999 and l <= peaks[0][1] < r and t <= peaks[0][2] < b
                if dx == dy == 0:
                    best = peaks[1]
                ranks.append(next((rank for rank, (_, a, c) in enumerate(peaks[1:], 1)
                                   if x <= a < u and y <= c < v), None))
            print(sigma, src, "first", best, "ranks of", dst, ranks)


def main(recto, color):
    page = cv.rotate(cv.imread(str(recto), 0), cv.ROTATE_90_COUNTERCLOCKWISE)
    assert page.shape == (1700, 1100)
    compare(page, PRINT, [0, .65, 1.1, 1.6], [128])
    assert sha256(color.read_bytes()).hexdigest() == "4de102db9aa7431307e4cda0bb2bf818d6c512dfc7f3f9080949940f2c095402"
    compare(cv.imread(str(color), 0), COLOR, [0, .4, .8, 1.2], [100, 140, 180])


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
