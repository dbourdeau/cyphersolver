"""Rank selected readings from 1609 glyph images. Pass the S 995 JPEG folder."""

import sys
from pathlib import Path
from hashlib import sha256
import numpy as np
from PIL import Image
from opening_check import words
from replay_frame04 import DIRECTORY, read_tsv

sys.path.insert(0, str(DIRECTORY.parent.parent))
from lang import lm, corpora

HASHES = {
    3: "99e21ab11ff2f29ecd2c4504981f4d81cdd1928ed5019aeecb8b15b472359eb8",
    4: "6ef037af3d003981a157683fe481597ea16c60876179e9089f96dba2395b3b04",
    7: "3acdcd2c61e7b6784a809fb2c34c1deabe5f98561543c9da45ba6d672e207fd4",
}
key = {
    r[c]: r["shape"] for r in read_tsv("lower-grid.tsv") for c in ("zero", "one", "two")
}
# word start/end y, boundaries
runs = {
    15: (
        "vertrawen",
        821,
        822,
        [1852, 1864, 1874, 1883, 1894, 1904, 1913, 1923, 1934, 1946],
    ),
    19: (
        "eingelassen",
        871,
        874,
        [1396, 1407, 1417, 1426, 1436, 1446, 1456, 1466, 1474, 1482, 1493, 1505],
    ),
    25: (
        "generalschaft",
        930,
        932,
        [
            1666,
            1676,
            1687,
            1700,
            1711,
            1722,
            1731,
            1741,
            1752,
            1761,
            1772,
            1782,
            1792,
            1804,
        ],
    ),
    26: (
        "vorgezogen",
        934,
        934,
        [1838, 1850, 1859, 1868, 1878, 1889, 1899, 1909, 1918, 1928, 1940],
    ),
    27: ("vorweis", 956, 958, [1605, 1616, 1627, 1638, 1648, 1658, 1667, 1677]),
    33: (
        "brvderrathe",
        1068,
        1073,
        [1446, 1458, 1468, 1480, 1493, 1504, 1520, 1530, 1539, 1548, 1557, 1568],
    ),
    36: (
        "vatterlandt",
        1100,
        1104,
        [1538, 1550, 1560, 1571, 1582, 1593, 1604, 1614, 1625, 1636, 1647, 1660],
    ),
}
# S 995 frame 4. No plaintext or key assignments in the two postscript crops.
targets = {
    1: (760, 761, [1354, 1363, 1372, 1381, 1392, 1403]),
    2: (762, 763, [1411, 1421, 1429, 1436, 1444, 1454]),
    65: (
        1443,
        1445,
        [
            1645,
            1653,
            1662,
            1671,
            1679,
            1689,
            1699,
            1710,
            1720,
            1730,
            1738,
            1746,
            1754,
            1762,
            1771,
            1781,
        ],
    ),
    67: (1451, 1455, [1454, 1464, 1473, 1481, 1490, 1497, 1504, 1512, 1521, 1532]),
}


def features(im, band, threshold, dx=0, dy=0):
    a, b, x = band
    result = []
    for i, y in enumerate(np.linspace(a, b, len(x) - 1)):
        cy = round(y) + dy
        cell = im.crop((x[i] + dx, cy - 6, x[i + 1] + dx, cy + 7)).point(
            lambda v: max(0, 180 - v)
        )
        box = cell.point(lambda v: 255 if v > threshold else 0).getbbox()
        z = np.asarray(
            cell.crop(box).resize((9, 9), Image.Resampling.BILINEAR), dtype=float
        ).ravel()
        result.append(z / np.linalg.norm(z))
    return np.array(result)


def rank(sim, letters, pool):
    # Give every letter of a shape the score of its best exemplar.
    scores = np.zeros((len(sim), 128))
    for c in sorted(set(key) - {"-"}):
        scores[:, ord(c)] = sim[:, [key[l] == key[c] for l in letters]].max(axis=1)
    rows = np.frombuffer("".join(pool).encode("ascii"), dtype=np.uint8).reshape(
        len(pool), len(sim)
    )
    totals = scores[np.arange(len(sim)), rows].sum(axis=1)
    order = np.argsort(-totals, kind="stable")
    return [pool[i] for i in order if totals[i] == totals[order[0]]], round(
        float(totals[order[0]] - totals[order[1]]), 4
    )


def opening(images, train, letters, groups, th, pools):
    # The right margin moves less than the postscript between the two exposures.
    band = (829, 832, [1880, 1889, 1899, 1909, 1917, 1927, 1937, 1946, 1953, 1964])
    keep = groups != 33
    reduced = "".join(c for c, ok in zip(letters, keep) if ok)
    for fr, dx, dy in [(4, 0, 0), (3, -1, -11)]:
        sims = features(images[fr], band, th, dx, dy) @ train.T
        print(
            "74",
            th,
            fr,
            "lexicon, period, union",
            *[rank(sims, letters, p) for p in pools],
        )
        print("74 without 33", rank(sims[:, keep], reduced, pools[-1]))

        # Compare the right bracket needed for r with a closed box.
        def best(c):
            return sims[:, [key[l] == key[c] for l in letters]].max(axis=1)

        print(
            "74 bracket minus box at 4,7,8,9",
            (best("r") - best("e"))[[3, 6, 7, 8]].round(4).tolist(),
        )
        shifted = 0
        for i, j in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            alt = features(images[fr], band, th, dx + i, dy + j)
            shifted += rank(alt @ train.T, letters, pools[-1])[0] == ["gebrvdere"]
        print("74 shifted", shifted, "of 4")


def main(folder):
    images = {}
    for n, h in HASHES.items():
        path = folder / f"{n:05d}.jpg"
        if sha256(path.read_bytes()).hexdigest() != h:
            raise ValueError(path)
        images[n] = Image.open(path).convert("L")
    text = lm.norm(
        corpora.text(lm.registry()[0]["de-1500s"]["sources"]), "early"
    ).replace("u", "v")
    vocab = set(text.split())
    lex = {w.replace("u", "v").replace("j", "i") for w in words if len(w) == 9}
    period = {w for w in vocab if len(w) == 9}
    nine = [sorted(p) for p in (lex, period, lex | period)]
    print("nine-letter pools", [len(p) for p in nine])
    pools = {
        65: sorted({w[:15] for w in vocab if len(w) >= 15}),
        67: sorted(w for w in vocab if len(w) == 9 and w.endswith("en")),
    }
    for n, w in [(1, "meine"), (2, "reise")]:
        pools[n] = sorted(t for t in vocab if len(t) == 5)
        assert w in pools[n]
    print("pool sizes", {n: len(p) for n, p in pools.items()})
    letters = "".join(w for w, *_ in runs.values())
    groups = np.array([n for n, (w, *_) in runs.items() for c in w])
    for th in (40, 60, 80, 100):
        train = np.vstack([features(images[7], band, th) for w, *band in runs.values()])
        sim = train @ train.T
        sim[groups[:, None] == groups] = -1
        predicted = "".join(letters[i] for i in sim.argmax(axis=1))
        print(
            th,
            "of",
            len(letters),
            "shape",
            sum(key[c] == key[d] for c, d in zip(letters, predicted, strict=True)),
            "letter",
            sum(c == d for c, d in zip(letters, predicted)),
        )
        opening(images, train, letters, groups, th, nine)
        for n, band in targets.items():
            for fr, dx, dy in [(4, 0, 0), (3, -4, -13)] if n >= 65 else [(4, 0, 0)]:
                test = features(images[fr], band, th, dx, dy)
                sims = test @ train.T
                winners, gap = rank(sims, letters, pools[n])
                print(n, fr, winners, "gap", gap)
                if n != 65:
                    continue
                # The previously proposed word is used only to summarize robustness.
                expected = ["circvmvallation"]
                for pos, other in ((3, "i"), (10, "e")):
                    row = sims[pos - 1]
                    proposed = expected[0][pos - 1]
                    diff = max(
                        row[k] for k, c in enumerate(letters) if key[c] == key[proposed]
                    ) - max(
                        row[k] for k, c in enumerate(letters) if key[c] == key[other]
                    )
                    print("cell", pos, "proposed minus copied", round(float(diff), 4))
                held = 0
                for drop in runs:
                    keep = groups != drop
                    reduced = "".join(c for c, ok in zip(letters, keep) if ok)
                    held += rank(sims[:, keep], reduced, pools[n])[0] == expected
                shifted = 0
                for i, j in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    alt = features(images[fr], band, th, dx + i, dy + j)
                    top = rank(alt @ train.T, letters, pools[n])[0]
                    shifted += top == expected
                    if top != expected:
                        print("shift", i, j, top)
                print(
                    "unique after dropping a group",
                    held,
                    "of 7, shifted",
                    shifted,
                    "of 4",
                )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
