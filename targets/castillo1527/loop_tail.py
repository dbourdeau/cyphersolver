"""Compare the disputed loop at 87 with all reviewed phi signs and x/d controls."""
import sys

from replay import rows
from stem_scan import cv, np, SHIFTS, local, peaks_for

# Upright page, x, y. The same 45-pixel window is used for each tail.
LOOPS = {
    87: (0, 673, 698),
    54: (0, 846, 628), 64: (0, 539, 662), 76: (0, 944, 667),
    105: (0, 630, 734), 189: (0, 657, 919), 244: (0, 966, 1046),
    275: (0, 354, 1151), 385: (1, 327, 343), 428: (1, 716, 402),
    470: (1, 358, 527), 486: (1, 946, 510), 505: (1, 967, 536),
    554: (1, 842, 644),
}
CONTROLS = {241: (0, 856, 1032), 300: (0, 666, 1183),
            184: (0, 474, 925), 199: (0, 375, 958),
            227: (0, 932, 1000), 319: (0, 894, 1223)}


def tail(crop, connectivity):
    _, labels, stats, _ = cv.connectedComponentsWithStats(crop, connectivity=8)
    k = 1 + stats[1:, 4].argmax()
    _, _, spaces, _ = cv.connectedComponentsWithStats(
        np.uint8(labels != k), connectivity=connectivity)
    a, b, w, h, _ = min((x, y, u, v, area) for x, y, u, v, area in spaces[1:].tolist()
                        if x and y and x+u < 45 and y+v < 45 and area >= 3)
    assert b+h+10 <= 45 and a >= 3 and a+w+3 <= 45
    return [int(np.count_nonzero(labels[b+h+d:b+h+d+3, a-3:a+w+3] == k))
            for d in (3, 5, 7)]


def main(paths):
    signs = [s for r in rows("decipherment.tsv") for s in r["reviewed_groups"].split()]
    assert {i for i, s in enumerate(signs, 1) if s == "phi"} == set(LOOPS) - {87}
    assert [signs[i-1] for i in CONTROLS] == [
        "dottedX", "dottedX", "cross3", "loop4", "fLoop", "loopTriangle"]
    pages = [255 - cv.rotate(cv.imread(p, 0), cv.ROTATE_90_COUNTERCLOCKWISE) for p in paths]
    assert len(pages) == 2 and all(p.shape == (1700, 1100) for p in pages)
    for i, (n, x, y) in LOOPS.items():
        counts = [tail(pages[n][y+dy-22:y+dy+23, x+dx-22:x+dx+23], c)
                  for dx, dy in SHIFTS for c in (8, 4)]
        print(i, counts[0], np.min(counts), np.max(counts))

    boxes = {i: (n, x-19, y-15, x+19, y+16)
             for i, (n, x, y) in (LOOPS | CONTROLS).items()}
    for sigma in (0, .65, 1.1, 1.6):
        ims = [cv.GaussianBlur(p, (0, 0), sigma) if sigma else p for p in pages]
        template = ims[0][683:714, 654:692]
        print(sigma, [peaks_for(template, p, 2)[i] for i, p in zip((1, 0), ims)])
        scores = {i: float((local(ims, 87, i, boxes) + local(ims, i, 87, boxes)).mean()/2)
                  for i in boxes if i != 87}
        print([(i, round(scores[i], 3)) for i in sorted(scores, key=scores.get, reverse=True)])


if __name__ == "__main__":
    main(sys.argv[1:])
