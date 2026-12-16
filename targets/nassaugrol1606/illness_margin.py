"""Inspect the first marks on P07. Pass the S 995 directory."""

from hashlib import sha256
from itertools import combinations
from pathlib import Path
from statistics import median
import sys

import numpy as np
from PIL import Image

from sibling_shapes import HASHES, features, key, runs


def edge(im, dx, dy):
    # Five scan lines per band. Follow the faint sloping line near the text.
    for y in [1415, 1430, 1440, 1450, 1460, 1470, 1475, 1490, 1510]:
        x = 1255 - round((y - 1460) * 0.061)

        def level(i):
            return median(im.getpixel((x + dx + i, y + dy + j)) for j in range(5))

        left = median(level(i) for i in (-4, -3, -2))
        middle = min(level(i) for i in (-1, 0, 1))
        right = median(level(i) for i in (2, 3))
        print(x + dx, y + dy, left, middle, right)


def main(folder):
    images = {}
    for n, h in HASHES.items():
        path = folder / f"{n:05d}.jpg"
        if sha256(path.read_bytes()).hexdigest() != h:
            raise ValueError(path)
        images[n] = Image.open(path).convert("L")
    letters = "".join(w for w, *_ in runs.values())
    groups = np.array([n for n, (w, *_) in runs.items() for c in w])
    rs = [i for i, c in enumerate(letters) if c == "r"]
    hs = [i for i, c in enumerate(letters) if c == "h"]
    for n, dx, dy in [(4, 0, 0), (3, -5, -13)]:
        edge(images[n], dx, dy)
        for th in (40, 60, 80, 100):
            train = np.vstack([features(images[7], band, th) for w, *band in runs.values()])
            ctrl = train @ train.T
            ctrl[groups[:, None] == groups] = -1

            def prefers_r(row):
                return row[rs].max() > row[hs].max()

            control = [sum(bool(prefers_r(ctrl[i])) for i in subset) for subset in (rs, hs)]
            test = features(images[n], (1460, 1462, [1258, 1267, 1277]), th, dx, dy)
            sims = test @ train.T
            closest = "".join(letters[i] for i in sims.argmax(axis=1))
            best_h = sims[1, hs].max()
            wins = sum(
                bool(max(sims[1, i], sims[1, j]) > best_h)
                for i, j in combinations(rs, 2)
            )
            print(n, th, closest, "".join(key[c] for c in closest), wins, control)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
