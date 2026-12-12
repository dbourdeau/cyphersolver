"""Compare the four dark marks on 179r in the exhibition plate. Requires Pillow."""

from hashlib import sha256
from pathlib import Path
import sys

from PIL import Image, ImageFilter

from replay import rows

# Every i/y position in a recto word currently marked read.
CONTROLS = {
    108: (361, 280, 384, 305),
    131: (143, 335, 171, 361),
    133: (195, 335, 215, 357),
    175: (364, 387, 384, 407),
    207: (334, 438, 359, 464),
    209: (399, 434, 419, 460),
    218: (198, 464, 222, 485),
    253: (341, 511, 369, 536),
    259: (495, 517, 518, 543),
    281: (235, 552, 251, 582),
    301: (330, 588, 351, 613),
    341: (238, 666, 260, 691),
}

JPEG = "4de102db9aa7431307e4cda0bb2bf818d6c512dfc7f3f9080949940f2c095402"
BODY = (63, 143, 539, 734)
PATCHES = {
    "r.6.14": (402, 285, 424, 308),
    "r.9.2": (106, 365, 127, 385),
    "r.14.14": (468, 495, 486, 520),
    "r.22.7": (265, 693, 283, 716),
}


def peaks(gray, width):
    # Minimize the brightest pixel in a square that lies wholly inside BODY.
    filtered = gray.filter(ImageFilter.MaxFilter(width))
    x0, y0, x1, y1 = BODY
    r = width // 2
    pixels = filtered.load()
    candidates = sorted(
        (pixels[x, y], x, y)
        for y in range(y0 + r, y1 - r)
        for x in range(x0 + r, x1 - r)
        if pixels[x, y] < 220
    )
    chosen = []
    for value, x, y in candidates:
        if all(max(abs(x - u), abs(y - v)) > 13 for _, u, v in chosen):
            chosen.append((value, x, y))
            if len(chosen) == 6:
                break
    return chosen


def holes(crop, threshold):
    # Light regions reaching the edge are background, including diagonal paths.
    w, h = crop.size
    remaining = {(x, y) for x in range(w) for y in range(h)
                 if crop.getpixel((x, y)) >= threshold}
    areas = []
    while remaining:
        queue = [remaining.pop()]
        for x, y in queue:
            for u in range(x - 1, x + 2):
                for v in range(y - 1, y + 2):
                    if (u, v) in remaining:
                        remaining.remove((u, v))
                        queue.append((u, v))
        if all(0 < x < w - 1 and 0 < y < h - 1 for x, y in queue):
            areas.append(len(queue))
    return sorted(areas, reverse=True)


def main(path):
    if sha256(path.read_bytes()).hexdigest() != JPEG:
        raise ValueError("Expected the unmodified embedded colour JPEG from page 60")
    gray = Image.open(path).convert("L")
    for width in (3, 5, 7, 9):
        print(width, peaks(gray, width))
    positions = {i for w in rows("word_alignment.tsv")
                 if w["status"] == "read" and w["from"].startswith("179r")
                 for i, c in enumerate(w["working_decode"], int(w["first"]))
                 if c in "iy"}
    assert positions == set(CONTROLS)
    for label, bounds in {**PATCHES, **CONTROLS}.items():
        x, y, right, bottom = bounds
        for k in (-2, 0, 2):
            patch = gray.crop((x - k, y - k, right + k, bottom + k))
            interior = patch.filter(ImageFilter.MaxFilter(5)).crop(
                (2, 2, patch.width - 2, patch.height - 2)
            )
            print(label, k, interior.getextrema()[0],
                  [max(holes(patch, t), default=0) for t in range(100, 201, 10)])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
