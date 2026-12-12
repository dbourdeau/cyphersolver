"""Compare the cape crossing with both complete families of crossed signs."""
import sys
from stem_scan import cv, np, local
from replay import rows

CENTERS = {
    49: (661, 627), 57: (947, 636), 66: (600, 664), 88: (706, 704),
    93: (854, 708), 132: (481, 810), 143: (862, 813), 172: (675, 883),
    214: (363, 997), 224: (808, 992), 225: (841, 996), 273: (910, 1116),
    286: (764, 1146), 294: (430, 1187), 322: (421, 1257), 344: (673, 1292),
    350: (932, 1301), 356: (541, 1325), 429: (752, 410), 430: (783, 413),
    464: (790, 482), 479: (702, 514), 489: (355, 563), 526: (355, 628),
    538: (904, 608), 539: (935, 607), 573: (881, 680)
}


def depth(ink):
    # At each column, measure the climb from the shallower of the two
    # flanking low points of the lower contour. Image y increases down.
    y = len(ink) - 1 - np.argmax(ink[::-1], axis=0)
    left = np.maximum.accumulate(y)
    right = np.maximum.accumulate(y[::-1])[::-1]
    return int(np.max(np.minimum(left, right) - y))


def measure(page, x, y):
    patch = page[y-17:y+17, x-17:x+18]
    _, labels, stats, _ = cv.connectedComponentsWithStats(patch, connectivity=8)
    k = 1 + np.argmax(stats[1:, cv.CC_STAT_AREA])
    a, b, w, h, _ = stats[k]
    ink = labels[b:b+h, a:a+w] == k
    return depth(ink), depth(ink[::-1])


def main(paths):
    from stem_scan import peaks_for
    pages = [255 - cv.rotate(cv.imread(p, 0), cv.ROTATE_90_COUNTERCLOCKWISE) for p in paths]
    assert len(pages) == 2 and all(p.shape == (1700, 1100) for p in pages)
    signs = " ".join(r["reviewed_groups"] for r in rows("decipherment.tsv")).split()
    assert set(CENTERS) == {i for i, s in enumerate(signs, 1) if s in ("triangle", "chi", "x")}
    print("recto peaks", peaks_for(pages[0][619:653, 930:965], pages[0], 5))
    for i, (x, y) in CENTERS.items():
        depths = [measure(pages[int(i >= 366)], x+dx, y+dy)
                  for dx in range(-1, 2) for dy in range(-1, 2)]
        print(i, signs[i-1], depths[4], sorted(set(depths)))


if __name__ == "__main__":
    main(sys.argv[1:])
