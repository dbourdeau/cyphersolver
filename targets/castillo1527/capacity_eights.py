"""Rank 190 among all recto eights in three reproductions and compare the verso."""
from itertools import permutations
import sys

from capacity_check import normalize, sign_evidence, pattern_at
from plume_scan import capacities
from replay import rows
from stem_scan import cv, local, np
from verso_collation.eight_forms import measure
from PIL import Image

# Additional centers on the upright bitonal recto. Other plates use the
# pre-existing twenty-sign table, with the extra r.11.10 center below.
FRONT = {
    2: (396, 554), 27: (642, 593), 45: (546, 630), 65: (574, 664),
    91: (794, 708), 118: (524, 774), 155: (662, 848), 180: (948, 895),
    190: (696, 923), 198: (980, 929), 240: (813, 1041), 246: (410, 1075),
    327: (636, 1260),
}


# All t positions in accepted recto words. Twenty needs t at 190.
T_SIGNS = {
    80: (418, 704), 137: (666, 812), 159: (781, 850), 171: (631, 890),
    193: (794, 924), 212: (951, 960), 220: (643, 995), 238: (725, 1044),
    248: (494, 1072), 293: (394, 1189), 297: (554, 1180),
}


def alternatives(signs):
    words = rows("word_alignment.tsv")
    assert set(T_SIGNS) == {int(w["first"]) + k for w in words
                            if w["status"] == "read" and w["from"].startswith("179r")
                            for k, ch in enumerate(normalize(w["reading"])) if ch == "t"}
    for face in ("179r", "179v"):
        train = [w for w in words if w["from"].startswith(face)
                 and (int(w["first"]) > 277 or int(w["last"]) < 137)
                 and normalize(w["reading"]) not in ("que", "cinco")]
        mask, _ = pattern_at(signs, sign_evidence(signs, train), 186, 192)
        print(face, mask)
        for letter in "?castz":
            trial = mask[:4] + letter + mask[5:]
            print(trial, capacities(trial))


def compare(pages, centers, sizes):
    for w, h in sizes:
        boxes = {i: (int(i > 365), x-w, y-h, x+w, y+h) for i, (x, y) in centers.items()}
        direct = {(a, b): float(np.mean(local(pages, a, b, boxes)))
                  for a, b in permutations(boxes, 2)}
        scores = {(a, b): (v + direct[b, a])/2 for (a, b), v in direct.items()}

        def rank(a, pool):
            return sorted((b for b in pool if b != a), key=lambda b: -scores[a, b])

        recto = sorted(FRONT)
        near = rank(190, recto)
        print(2*w, 2*h, [(i, round(scores[190, i], 4)) for i in near[:2]],
              "reverse", rank(65, recto).index(190)+1)
        refs = [i for i in recto if i != 190]
        margins = {}
        for i in recto:
            if i != 65:
                other = max(scores[i, j] for j in refs if j not in (i, 65))
                margins[i] = round(scores[i, 65] - other, 4)
        print("positive margins for 65", {i: v for i, v in margins.items() if v > 0})
        # Move each query center in turn, keeping all references fixed.
        trials = {}
        for query in margins:
            page, l, t, r, b = boxes[query]
            pool = [i for i in refs if i != query]
            trials[query] = []
            for dx in (-2, 0, 2):
                for dy in (-2, 0, 2):
                    moved = boxes | {query: (page, l+dx, t+dy, r+dx, b+dy)}
                    values = {i: (float(np.mean(local(pages, query, i, moved)))
                                  + float(np.mean(local(pages, i, query, moved)))) / 2
                              for i in pool}
                    advantage = values.pop(65) - max(values.values())
                    trials[query].append(round(advantage, 4))
            assert trials[query][4] == margins[query]
        target = trials.pop(190)
        best = [max(v[k] for v in trials.values()) for k in range(9)]
        print("shifted range", min(target), max(target), "control max", max(best),
              "wins at equal offsets", sum(t > c for t, c in zip(target, best)))
        if 575 in boxes:
            extended = boxes | {i: (0, x-w, y-h, x+w, y+h) for i, (x, y) in T_SIGNS.items()}
            ts = {i: float((local(pages, 190, i, extended) +
                            local(pages, i, 190, extended)).mean()/2) for i in T_SIGNS}
            best_t = max(ts, key=ts.get)
            print("best t", best_t, round(ts[best_t], 4))
            print("all 190 to 65, 575", *(rank(190, boxes).index(i)+1 for i in (65, 575)),
                  "65 to 575", rank(65, boxes).index(575)+1,
                  "575 to 65", rank(575, boxes).index(65)+1)


def main(color, publisher, recto, verso):
    signs = {f"{r['folio_line'][3:].replace('.', '')}.{j}": s
             for r in rows("decipherment.tsv")
             for j, s in enumerate(r["reviewed_groups"].split(), 1)}
    alternatives(list(signs.values()))
    ids = {name: i for i, name in enumerate(signs, 1)}
    expected = {ids[k] for k, v in signs.items() if v in ("8", "closedEight", "tinyCross")}
    table = rows("verso_collation/eight_forms.tsv")
    back = {ids[r["location"]]: (int(r["second_x"]), int(r["second_y"]))
            for r in table if r["location"].startswith("v")}
    assert set(FRONT) | set(back) == expected
    for path, col, center in ((color, "primary", (330, 422)), (publisher, "second", (307, 383))):
        page = Image.open(path).convert("L")
        centers = {ids[r["location"]]: (int(r[col+"_x"]), int(r[col+"_y"]))
                   for r in table if r["location"].startswith("r")}
        centers[190] = center
        assert centers.keys() == FRONT.keys()
        print(col)
        for i in (65, 190):
            print(i, measure(page, centers[i], False))
        compare([255-np.asarray(page)], centers, ((8, 9), (9, 10), (10, 11)))
    pages = [255-cv.rotate(cv.imread(path, 0), cv.ROTATE_90_COUNTERCLOCKWISE)
             for path in (recto, verso)]
    print("bitonal")
    compare(pages, FRONT | back, ((12, 14), (14, 16), (16, 18)))


if __name__ == "__main__":
    main(*sys.argv[1:])
