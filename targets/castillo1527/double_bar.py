"""Test the tentative doubleb at 384 without changing either transcription."""
import sys

from capacity_check import pattern_at, sign_evidence
from replay import HERE, rows
from stem_scan import cv, np, local, peaks_for

# Centres on the upright Mena García plates, in native pixels.
CENTRES = {
    33: (819, 585), 73: (848, 662), 109: (792, 736), 127: (921, 778),
    160: (857, 846), 183: (438, 912), 194: (823, 917), 229: (359, 1035),
    256: (830, 1069), 304: (829, 1187), 334: (932, 1260),
    384: (294, 344), 402: (292, 385), 436: (314, 460), 461: (672, 475),
    474: (517, 519), 551: (733, 640),
}
CONTROLS = {
    # Negative IDs mark off-family peaks, not individual sign centres.
    -1: (598, 737), -2: (376, 462),
    74: (878, 676), 209: (810, 956), 293: (394, 1189),
    385: (331, 345), 391: (558, 342),
}


def readings():
    signs = " ".join(r["reviewed_groups"] for r in rows("decipherment.tsv")).split()
    assert set(CENTRES) - {384} == {i for i, s in enumerate(signs, 1) if s == "tDouble"}
    assert signs[383] == "uprightDouble"
    other = [t for line in (HERE / "verso_collation/reader.tsv").read_text().splitlines()
             for t in line.split()[1:] if t not in (":", "/")]
    assert len(other) == len(signs) - 365
    print("Reader", [(i, t) for i, t in enumerate(other, 366) if t.startswith("doubleb")])
    words = [w for w in rows("word_alignment.tsv") if w["reading"] != "con"]
    for face in ("179r", "179v"):
        train = [w for w in words if w["from"].startswith(face)]
        for label in ("uprightDouble", "tDouble"):
            signs[383] = label
            ev = sign_evidence(signs, train)
            print(face, label, pattern_at(signs, ev, 383, 385), dict(ev["tDouble"]))


def check(pages, sigma):
    images = [cv.GaussianBlur(p, (0, 0), sigma) if sigma else p for p in pages]
    print("sigma", sigma)
    for size in (12, 14, 16):
        boxes = {i: (int(i >= 366 or i == -2), x-size, y-20, x+size+1, y+20)
                 for i, (x, y) in (CENTRES | CONTROLS).items()}
        _, l, t, r, b = boxes[384]
        for face, x, y, end in [(0, 315, 480, 1370), (1, 263, 276, 765)]:
            peaks = peaks_for(images[1][t:b, l:r], images[face][y:end, x:1010], 3)
            print(size, face, [(s, a+x, c+y) for s, a, c in peaks])
        scores = {j: (local(images, 384, j, boxes) + local(images, j, 384, boxes))/2
                  for j in boxes if j != 384}
        best = max(CONTROLS, key=lambda j: scores[j].mean())
        wins = sum(v.mean() > scores[best].mean() for j, v in scores.items() if j in CENTRES)
        print(size, "leaders by shift", np.array(list(scores))[np.argmax(list(scores.values()), axis=0)],
              "best control", best, "above control", wins)


if __name__ == "__main__":
    readings()
    pages = [255 - cv.rotate(cv.imread(p, 0), cv.ROTATE_90_COUNTERCLOCKWISE)
             for p in sys.argv[1:]]
    assert len(pages) == 2 and all(p.shape == (1700, 1100) for p in pages)
    for sigma in (0, .65, 1.1, 1.6):
        check(pages, sigma)
