"""Compare the three proposed c readings with all members of both loop families."""
from itertools import combinations, permutations
from statistics import mean
import sys

from replay import rows
from stem_scan import BOXES, cv, local, np


CENTERS = {
    96: (961, 721), 115: (391, 786), 140: (773, 812), 158: (785, 848),
    182: (406, 923), 185: (515, 920), 228: (959, 1005), 257: (868, 1084),
    308: (358, 1186), 347: (792, 1299), 416: (890, 377), 419: (321, 427),
    441: (548, 449), 468: (287, 536), 525: (326, 629), 535: (770, 612),
    559: (406, 667), 581: (479, 735), 594: (371, 775),
}
TEST = (182, 419, 525)


WEB = {
    396: (325, 76), 412: (311, 94), 416: (411, 100), 419: (65, 130),
    441: (204, 144), 468: (45, 196), 525: (69, 253), 535: (338, 244),
    559: (115, 277), 569: (312, 283), 581: (160, 315), 594: (96, 342),
}


def scores(pages, centers, w, h):
    print("size", 2*w, 2*h)
    boxes = {i: (int(i > 365 and len(pages) == 2), x-w, y-h, x+w, y+h)
             for i, (x, y) in centers.items()}
    raw = {(i, j): float(np.mean(local(pages, i, j, boxes)))
           for i, j in permutations(boxes, 2)}
    return {(i, j): (v + raw[j, i])/2 for (i, j), v in raw.items()}


def main(front, back, web):
    pages = [255 - cv.rotate(cv.imread(p, 0), cv.ROTATE_90_COUNTERCLOCKWISE)
             for p in (front, back)]
    signs = {i: s for i, s in enumerate(" ".join(
        row["reviewed_groups"] for row in rows("decipherment.tsv")).split(), 1)}
    assert set(CENTERS) == {i for i, s in signs.items() if s in ("kinkTwo", "oHash")}
    six = {i for i, s in signs.items() if s == "6"}
    centers = CENTERS.copy()
    for i in sorted(six):
        _, l, t, r, b = BOXES[i]
        centers[i] = ((l+r)//2, (t+b)//2)
    accepted = {i for w in rows("word_alignment.tsv") if w["status"] == "read"
                for i in range(int(w["first"]), int(w["last"])+1)}
    assert set(CENTERS)-accepted == {*TEST, 468}
    pool = sorted(set(CENTERS)-{468})
    for w, h in ((16, 14), (18, 16), (19, 18)):
        score = scores(pages, centers, w, h)

        def closest(i, choices):
            j = max(choices, key=lambda j: score[i, j])
            return j, round(score[i, j], 4)

        for i in TEST:
            print(i, "other proposal", closest(i, set(TEST)-{i}),
                  "accepted e", closest(i, set(pool)-set(TEST)), "6", closest(i, six))
            own = {j for j in pool if (i > 365) == (j > 365)} - set(TEST)
            print("same face e", closest(i, own))
        print("nearest in same family", sum(
            signs[i] == signs[closest(i, set(centers)-{i})[0]] for i in centers), "of", len(centers))

        def compact(group):
            return mean(score[i, j] for i, j in combinations(group, 2))

        alternatives = [group for group in combinations(pool, 3)
                        if sum(signs[i] == "oHash" for i in group) == 1]
        print("mean", round(compact(TEST), 4), "rank",
              1+sum(compact(g) > compact(TEST) for g in alternatives), "of", len(alternatives))


    image = 255 - cv.imread(web, 0)
    assert image.shape == (735, 530)
    assert set(WEB) == {i for i in centers if i > 365}
    for w, h in ((10, 8), (11, 9), (12, 10)):
        score = scores([image], WEB, w, h)
        for i in (419, 525):
            print(i, "nearest three", sorted(
                [(round(score[i, j], 4), j) for j in WEB if j != i], reverse=True)[:3])


if __name__ == "__main__":
    main(*sys.argv[1:])
