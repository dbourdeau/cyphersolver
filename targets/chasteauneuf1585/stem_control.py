"""Measure the effect of contrast on the two possible m signs and known a forms."""
import sys

import cv2 as cv
import numpy as np


def shape(crop, threshold):
    # Retain the largest connected stroke and center on its ink, keeping
    # its proportions. Isolated dots are excluded from this stem comparison.
    _, labels, stats, _ = cv.connectedComponentsWithStats(np.uint8(crop > threshold))
    main = 1 + stats[1:, cv.CC_STAT_AREA].argmax()
    ink = np.maximum(crop.astype("float32")-threshold, 0) * (labels == main)
    m = cv.moments(ink)
    x, y = m["m10"]/m["m00"], m["m01"]/m["m00"]
    scale = 9 / np.sqrt((m["mu20"]+m["mu02"])/m["m00"])
    matrix = np.array([[scale, 0, 31.5-scale*x], [0, scale, 31.5-scale*y]])
    patch = cv.warpAffine(ink, matrix, (64, 64))
    v = cv.GaussianBlur(patch, (0, 0), 1.6).ravel()
    return stats[main, 2:4].tolist(), v / np.linalg.norm(v)


def main(upper, table):
    page, key = (255-cv.imread(path, 0) for path in (upper, table))
    assert page.shape == (361, 1432) and key.shape == (160, 574)
    print("OpenCV", cv.__version__, "NumPy", np.__version__)
    for level in (55, 85):
        print("Table threshold", level)
        _, m = shape(key[32:42, 243:249], level)
        _, a = shape(key[56:66, 6:15], level)
        for ref, x, y, u, v in (("1.32", 1361, 15, 1401, 70), ("6.3", 119, 303, 159, 327),
                               ("1.12", 467, 19, 502, 70), ("3.12", 444, 115, 490, 170),
                               ("6.4", 161, 293, 201, 343)):
            for t in (65, 85, 110, 140):
                size, z = shape(page[y:v, x:u], t)
                print(ref, t, size, "m1 %.3f a2 %.3f" % (m @ z, a @ z))


if __name__ == "__main__":
    main(*sys.argv[1:])
