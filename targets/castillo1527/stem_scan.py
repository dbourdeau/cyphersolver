"""Find the double stem across the native plates, then compare selected neighbors."""
from pathlib import Path
import sys

import cv2 as cv
import numpy as np

# Position: (image, left, top, right, bottom), after turning the page upright.
BOXES = {
    186: (0, 539, 903, 575, 927),
    438: (1, 399, 435, 436, 468),
    336: (0, 343, 1274, 379, 1310),
    123: (0, 722, 757, 758, 792),
    46: (0, 557, 616, 592, 644),
    170: (0, 590, 870, 630, 897),
    396: (1, 731, 324, 763, 353),
    412: (1, 706, 356, 744, 382),
    569: (1, 714, 663, 747, 688),
    124: (0, 758, 768, 798, 795),
    337: (0, 378, 1278, 423, 1307),
    439: (1, 439, 434, 483, 465),
    216: (0, 423, 987, 466, 1019),
}
GROUPS = {"q": (123, 336, 438), "c": (46, 170, 396, 412, 569),
          "u": (124, 337, 439, 216)}
SHIFTS = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]


def responses(template, page):
    for scale in (0.8, 1.0, 1.2):
        t = cv.resize(template, None, fx=scale, fy=scale)
        h, w = t.shape
        yield cv.matchTemplate(page, t, cv.TM_CCOEFF_NORMED), w // 2, h // 2


def peaks_for(template, image, count=4):
    peaks = []
    for scores, dx, dy in responses(template, image):
        maxima = cv.dilate(scores, np.ones((15, 15), np.uint8))
        for y, x in zip(*np.where((scores >= maxima) & (scores > .4))):
            peaks.append((round(float(scores[y, x]), 4), int(x+dx), int(y+dy)))
    kept = []
    for value, x, y in sorted(peaks, reverse=True):
        if not any(abs(x-i) < 18 and abs(y-j) < 18 for _, i, j in kept):
            kept.append((value, x, y))
            if len(kept) == count:
                break
    return kept


def whole(images, source):
    n, l, t, r, b = BOXES[source]
    print("opposite page", source, peaks_for(images[n][t:b, l:r], images[1-n]))


def local(images, src, dst, boxes=BOXES):
    n, l, t, r, b = boxes[src]
    m, x, y, u, v = boxes[dst]
    a, c = (x+u)//2, (y+v)//2
    patch = images[m][c-32:c+32, a-32:a+32]
    scores = []
    for dx, dy in SHIFTS:
        template = images[n][t+dy:b+dy, l+dx:r+dx]
        scores.append(max(float(score[23-j:42-j, 23-i:42-i].max())
                          for score, i, j in responses(template, patch)))
    return np.array(scores)


def compare(images):
    pairs = {(i, j): local(images, i, j) for i in BOXES for j in BOXES if i != j}
    for src in BOXES:
        scores = {j: (pairs[src, j] + pairs[j, src]) / 2
                  for j in BOXES if j not in (src, 186)}
        means = {k: np.mean([scores[j] for j in group if j in scores])
                 for k, group in GROUPS.items()}
        nearest = max(scores, key=lambda j: scores[j].mean())
        print(src, "closest", nearest, "mean q c u",
              *(round(float(x), 4) for x in means.values()))
        if src == 186:
            print("closest per shift", [max(scores, key=lambda j: scores[j][i])
                                         for i in range(len(SHIFTS))])


def main(paths):
    pages = [255 - cv.rotate(cv.imread(str(p), 0), cv.ROTATE_90_COUNTERCLOCKWISE)
             for p in paths]
    assert len(pages) == 2 and all(page.shape == (1700, 1100) for page in pages)
    print("OpenCV", cv.__version__, "NumPy", np.__version__)
    for sigma in (0, .65, 1.1, 1.6):
        print("sigma", sigma)
        images = [cv.GaussianBlur(p, (0, 0), sigma) if sigma else p for p in pages]
        for source in (438, 186):
            whole(images, source)
        compare(images)


if __name__ == "__main__":
    main([Path(arg) for arg in sys.argv[1:]])
