"""Recover row heads from the figures alone using Cyphersolver's es-modern four-grams."""
import sys
from pathlib import Path
import re
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from lang import lm


def runs(doc):
    text = (HERE / f"{doc}/transcription.txt").read_text(encoding="utf-8")
    return [[(int(s) - 1) % 100 for s in line.split()]
            for line in re.findall(r"(?m)(?:^\d\d(?: \d\d)*\n)+", text)]


def fit(label, blocks, mask=False):
    active = {x // 26 for r in blocks for x in r if not mask or x < 78}
    dimensions = tuple(26 if b in active else 1 for b in range(4))
    heads = np.ogrid[tuple(slice(n) for n in dimensions)]
    values = {i: (heads[i // 26] + i) % 26 for i in range(100) if i // 26 in active}
    # Sum each four-gram only over the rows it touches, then broadcast.
    parts = {}
    for block in blocks:
        window = []
        for sign in block:
            if sign not in values:
                window = []
                continue
            window = window[-3:] + [values[sign]]
            if len(window) == 4:
                a, b, c, d = window
                idx = ((a * 26 + b) * 26 + c) * 26 + d
                if idx.shape not in parts:
                    parts[idx.shape] = np.zeros(idx.shape)
                parts[idx.shape] += model[idx]
    scores = np.zeros(dimensions)
    for part in parts.values():
        scores += part
    assert np.count_nonzero(scores == scores.max()) == 1
    indices = np.unravel_index(scores.argmax(), dimensions)
    result = "".join(chr(65 + x) if n > 1 else "-" for x, n in zip(indices, dimensions))
    print(label, sum(map(len, blocks)), "groups,", scores.size, "settings,", result)
    return result


if __name__ == "__main__":
    model = lm.load("es-modern", order=4, spaces=False).lp
    r = runs("8575")
    assert fit("8575", r) == "AMIO"
    assert fit("sheet 1", r[:5] + [r[5][:-7]]) == "AMIO"
    assert fit("sheet 2", [r[5][-7:]] + r[6:]) == "AMIO"
    assert r[-1][-1] == 78
    r[-1][-1] = 88
    assert fit("final pair 89", r) == "AMIO"
