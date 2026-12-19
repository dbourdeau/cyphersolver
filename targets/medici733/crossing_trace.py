"""Transfer a stroke from v9.5 to r13.18 and optionally export the trial reading."""
import argparse
import csv
import sys
from itertools import product
from pathlib import Path
from PIL import Image
from inspect_signs import OPPOSITE, SCANS
from last_line import transcription


def measure(directory, rows):
    images = {f: Image.open(directory / file).convert("L") for f, file in SCANS.items()}
    assert all(im.size == (1272, 1778) for im in images.values())
    front = images["r"]
    back = images["v"].transform(front.size, Image.Transform.AFFINE, OPPOSITE["r"],
                                 Image.Resampling.BILINEAR)
    centers = {r[2]: (int(r[3]), int(r[4])) for r in rows}
    offsets = range(12, 20)

    def trace(ref):
        x, y = centers[ref]
        return [min(range(-4, 13), key=lambda dx: images[ref[0]].getpixel((x+dx, y+dy)))
                for dy in offsets]

    path = trace("v9.5")
    print("v9.5", path, "r13.18", trace("r13.18"), file=sys.stderr)
    x, y = centers["r13.18"]
    for name, coords in [("direct", path), ("reversed", path[::-1]),
                         ("right", [u+5 for u in path]), ("left", [u-5 for u in path])]:
        points = [(x+dx, y+dy) for dx, dy in zip(coords, offsets)]
        levels = [front.getpixel(p) for p in points]
        shifts = [[back.getpixel((u+i, v+j))-value for (u, v), value in zip(points, levels)]
                  for i, j in product(range(-2, 3), repeat=2)]
        means = [sum(s)/len(s) for s in shifts]
        print(name, "mean gray", sum(levels)/len(levels), "reverse minus front",
              min(means), max(means), "minimum darker points",
              min(sum(d > 0 for d in s) for s in shifts), file=sys.stderr)


def trial(rows):
    by_ref = {r[2]: r for r in rows}
    assert by_ref["r13.18"][5] == "?"
    family, base, mark = by_ref["v9.5"][5:8]
    assert (family, base, mark) == ("r17.5", "crossed_seven", "none")
    for i in range(-1, 3):
        if i:
            assert by_ref[f"r13.{18+i}"][5] == by_ref[f"v9.{5+i}"][5] != "?"
    for r in rows:
        if r[2] == "r13.18":
            r = (*r[:5], family, base, mark, *r[8:10], "Trial only, see crossing_trace.py")
        yield r


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scans", type=Path)
    parser.add_argument("--trial", action="store_true", help="write headerless trial rows to stdout")
    args = parser.parse_args()
    rows = list(transcription())
    measure(args.scans, rows)
    variant = list(trial(rows))
    if args.trial:
        csv.writer(sys.stdout, delimiter="\t", lineterminator="\n").writerows(variant)
