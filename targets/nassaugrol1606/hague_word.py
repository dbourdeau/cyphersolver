"""Test the adjective before Sachen in B05–06. Pass the native S 995 folder."""

import sys
from hashlib import sha256
from pathlib import Path

import numpy as np
from PIL import Image

from opening_check import differences, words
from sibling_shapes import HASHES, corpora, features, key, lm, rank, read_tsv, runs

FIRST = (878, 882, [1875, 1886, 1897, 1906, 1915, 1925, 1933, 1940, 1951])
SECOND = (881, 883, [1309, 1319, 1328, 1336, 1345, 1355, 1368])


def main(folder):
    images = {}
    for n, h in HASHES.items():
        path = folder / f"{n:05d}.jpg"
        if sha256(path.read_bytes()).hexdigest() != h:
            raise ValueError(path)
        images[n] = Image.open(path).convert("L")
    text = lm.norm(corpora.text(lm.registry()[0]["de-1500s"]["sources"]), "early")
    period = text.replace("u", "v").split()
    lex = [w.replace("u", "v").replace("j", "i") for w in words]
    signs = " ".join(r["signs"] for r in read_tsv("frame04-samples.tsv")[51:53]).split()
    for vocab in (lex, period, lex + period):
        pool = sorted({w for w in vocab if len(w) == len(signs)})
        print("pool", len(pool))
        for dots in (True, False):
            print("dots", dots, [(w, d) for w in pool
                                  if len(d := differences(w, signs, dots)) <= 2])
    pairs = {(a, b) for a, b in zip(period, period[1:]) if len(a) + len(b) == 14}
    for dots in (True, False):
        print("pairs", len(pairs), "dots", dots, sorted(
            (a, b) for a, b in pairs if len(differences(a + b, signs, dots)) <= 1))
    letters = "".join(w for w, *_ in runs.values())
    groups = np.array([n for n, (w, *_) in runs.items() for c in w])
    for th in (40, 60, 80, 100):
        train = np.vstack([features(images[7], band, th) for w, *band in runs.values()])
        # Classify known t and bracket cells without their own numbered group.
        control = train @ train.T
        control[groups[:, None] == groups] = -1
        def margin(row):
            def best(c):
                return max(v for v, l in zip(row, letters) if key[l] == key[c])
            return round(float(best("t") - best("l")), 4)

        for chars in ("t", "blv"):
            print("control", th, chars, [margin(row) for row, c in zip(control, letters)
                                        if c in chars])
        end = features(images[4], SECOND, th)
        for fr, dx, dy in [(4, 0, 0), (3, -1, -11)]:
            for i, j in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
                start = features(images[fr], FIRST, th, dx + i, dy + j)
                sims = np.vstack((start, end)) @ train.T
                print(fr, th, i, j, rank(sims, letters, pool),
                      "corner minus bracket", margin(sims[7]))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
