"""Repeat the six local transfer tests. Use the repository's pl-modern order-4 table."""
import hashlib
import random
import re
import sys
import unicodedata

import numpy as np

sys.dont_write_bytecode = True
import replay as r

sys.path.insert(0, str(r.HERE.parents[1]))
from lang import lm

DRAWS = 10000


def orbit_table():
    # First row-major cell of each orbit, then its clockwise rotations.
    grid = np.arange(400).reshape(20, 20)
    q = np.stack([np.rot90(grid, i).ravel() for i in range(4)], axis=1)
    return q[q[:, 0] == q.min(axis=1)]


def evaluate(n, first_row, table):
    key = np.array(r._load_key())
    for i, pid in enumerate(r.CHRON_ORDER):
        assert np.array_equal(np.rot90(key == 3, i), key == pid)
    rank = np.argsort(r.CHRON_ORDER)[key.ravel()]
    pages = r._load_grid(blind=True)
    values, slices = [], []
    for p, rows in enumerate(r.ADDED[n], 1):
        page = pages[f"{n}_p{p}"]
        idx = np.arange(20 * (first_row - 1 if p == 1 else 0), 20 * rows)
        slices.append((len(values), idx))
        for k in idx:
            cell = page[k // 20 + 1][k % 20]
            raw = "" if cell in ("[del]", "_") else r.polish(cell)
            values.append(re.sub("[^a-z]", "", unicodedata.normalize("NFD", raw.lower())))
    a = np.full((len(values), max(map(len, values))), -1, dtype=np.int32)
    for k, s in enumerate(values):
        a[k, :len(s)] = [ord(c) - 97 for c in s]

    def order(ranks):
        return np.concatenate([off + np.argsort(ranks[:, idx], axis=1, kind="stable")
                               for off, idx in slices], axis=1)

    def scores(paths):
        x = a[paths]
        x = x[x >= 0].reshape(len(paths), -1)
        code = ((x[:, :-3] * 26 + x[:, 1:-2]) * 26 + x[:, 2:-1]) * 26 + x[:, 3:]
        return table[code].sum(axis=1).astype(float) / code.shape[1]

    route = order(rank[None, :])[0]
    observed = scores(route[None, :])[0]
    print(n, first_row, len(values), sum(map(len, values)), f"{observed:.5f}", end="")
    orbits = orbit_table()
    for kind, seed in (("rows", 20261215), ("phase", 20261216),
                       ("rows2", 19317171 + int(n) + 100 * first_row),
                       ("turns", 19327171 + int(n) + 100 * first_row)):
        rng, fresh = random.Random(seed), np.random.default_rng(seed)
        samples = []
        for j in range(0, DRAWS, 128):
            b = min(128, DRAWS - j)
            if kind == "rows":
                paths = np.empty((b, len(route)), int)
                for draw in paths:
                    for k in range(0, len(route), 20):
                        row = list(range(k, k + 20))
                        rng.shuffle(row)
                        draw[k:k+20] = row
                paths = paths[:, route]
            elif kind == "rows2":
                rows = fresh.random((b, len(route)//20, 20)).argsort(axis=2)
                paths = (rows + np.arange(0, len(route), 20)[None, :, None]).reshape(b, -1)[:, route]
            else:
                ranks = np.empty((b, 400), int)
                if kind == "phase":
                    # Original control assigns labels clockwise, then sorts by 3,0,2,1.
                    phase = np.array([rng.randrange(4) for _ in range(100*b)]).reshape(b, 100, 1)
                    ranks[:, orbits] = np.argsort(r.CHRON_ORDER)[(phase + np.arange(4)) % 4]
                else:
                    # Physical control makes three consecutive counterclockwise turns.
                    phase = fresh.integers(4, size=(b, 100, 1))
                    ranks[:, orbits] = (phase - np.arange(4)) % 4
                paths = order(ranks)
            samples.extend(scores(paths))
        beats = np.count_nonzero(np.asarray(samples) >= observed)
        print(f"  {kind} {max(samples):.5f} {beats}/{DRAWS}", end="")
    print(flush=True)


if __name__ == "__main__":
    table = lm.load("pl-modern", order=4, spaces=False).lp
    path = r.HERE.parents[1] / "lang/cache/pl-modern.o4.ns.npy"
    print("pl-modern.o4.ns.npy", hashlib.sha256(path.read_bytes()).hexdigest())
    print("id first_row positions letters score, then control maximum and ties or wins")
    for doc in r.ADDED:
        evaluate(doc, 1, table)
        if doc in ("4679", "4681"):
            evaluate(doc, 14 if doc == "4679" else 7, table)
