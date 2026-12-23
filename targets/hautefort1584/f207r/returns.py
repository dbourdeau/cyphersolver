"""Check the two g stems against the five Zs on view 215 at half size."""
import csv
from itertools import product
from pathlib import Path
import sys

import cv2
import numpy as np


# Approximate top-centres in the scan used by calignon.py.
POINTS = {
    (2, 35): (4145, 1151),
    (16, 3): (3068, 2200),
    (5, 28): (4105, 1355),
    (8, 25): (4018, 1579),
    (19, 16): (3685, 2432),
    (22, 26): (4184, 2660),
    (24, 5): (3182, 2851),
}


def excursion(scan, x, y, threshold):
    """Largest increase in mean ink position between two rows in order."""
    positions = []
    for row in scan[y+22:y+41, x-16:x+20]:
        ink = np.flatnonzero(row < threshold)
        if len(ink) >= 2:
            positions.append(ink.mean())
    return max(v - min(positions[:i+1]) for i, v in enumerate(positions))


def main(path):
    scan = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if scan is None or scan.shape != (3400, 4821):
        raise ValueError("Expected view 215 at 50 percent")
    with Path(__file__).with_name("lines.tsv").open(encoding="utf-8") as f:
        labels = {(int(row["line"]), i): token
                  for row in csv.DictReader(f, delimiter="\t")
                  for i, token in enumerate(row["signs"].split(), 1)
                  if token in ("g", "Z")}
    assert labels.keys() == POINTS.keys(), labels
    for site, (x, y) in POINTS.items():
        values = [excursion(scan, x+dx, y+dy, t)
                  for t, dx, dy in product((130, 150, 170, 190), (-2, 0, 2), (-2, 0, 2))]
        print(site, labels[site], f"{min(values):.2f} to {max(values):.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
