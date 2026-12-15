"""Compare three box contexts without assigning plaintext. See README for IIIF crops."""
import csv
from itertools import permutations
from pathlib import Path
import sys

from PIL import Image, ImageChops, ImageOps

BASE = Path(__file__).resolve().parents[1]
CROPS = {
    "158": ((660, 175), ((60, 36, 155, 116), (161, 52, 228, 100),
                         (239, 49, 287, 99), (299, 61, 348, 102))),
    "160": ((925, 160), ((206, 66, 303, 115), (311, 66, 394, 120),
                         (404, 54, 460, 115), (460, 77, 478, 134))),
    "207": ((765, 200), ((180, 101, 239, 132), (247, 102, 288, 133),
                         (302, 94, 336, 133), (336, 105, 347, 144),
                         (364, 89, 394, 129), (394, 104, 403, 136))),
}


def patch(im, box, threshold):
    ink = im.crop(box).point(lambda p: 255 if p < threshold else 0)
    if not ink.getbbox():
        return None
    return ImageOps.pad(ink.crop(ink.getbbox()), (48, 48), color=0)


def similarity(a, b):
    # Dice after thresholding the resampled patches again.
    a, b = (x.point(lambda p: 255 if p >= 128 else 0) for x in (a, b))
    return round(200 * ImageChops.darker(a, b).histogram()[255] /
                 (a.histogram()[255] + b.histogram()[255]))


def sites():
    for path in sorted(BASE.glob("f*/lines.tsv")):
        with path.open(encoding="utf8") as src:
            for row in csv.DictReader(src, delimiter="\t"):
                seq = row["signs"].split()
                for i, sign in enumerate(seq):
                    if sign == "box":
                        print(path.parent.name, row["line"], i+1, seq[i-1:i+4])


def main(folder):
    sites()
    for threshold in (140, 165, 190):
        print("threshold", threshold)
        patches = {}
        for page, (size, boxes) in CROPS.items():
            im = Image.open(folder / f"h{page}box.jpg").convert("L")
            assert im.size == size, (page, im.size)
            patches[page] = [patch(im, box, threshold) for box in boxes]
        for page in ("158", "207"):
            if None in patches[page] or None in patches["160"]:
                print("160 vs", page, "incomplete ink")
                continue
            matrix = [[similarity(x, y) for y in patches[page]] for x in patches["160"]]
            print("160 vs", page, matrix)
            for idx in ((0, 1, 2, 3), (0, 2, 3)):
                scores = [sum(matrix[i][j] for i, j in zip(idx, order))
                          for order in permutations(idx)]
                print(idx, "ordered", scores[0], "best other", max(scores[1:]))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
