"""Recheck the local split and fixed-route control. Pass DVP III.txt (pdftotext -layout)."""
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import random
import sys

import numpy as np

from indicators import score_table, unpack
from replay import KEY, WIRES, decode, groups

DOC = "458"
RECORD = json.loads((Path(__file__).parent / "texts" / DOC / "reserve.json").read_text(encoding="utf-8"))
CUT = RECORD["cut_after_field"]
ABC = "абвгдежзиклмнопрстуфхцчшщьыюя"


def model(path):
    text = path.read_text(encoding="utf-8")[:650000].lower().translate(str.maketrans("ёйъэ", "еиье"))
    text = "".join(c for c in text if c in ABC)
    assert hashlib.sha256(text.encode()).hexdigest() == "b7acdfbd2e63ebc68cf5651e7e83ca5bf138d313caa60a3bd6837f3c78a3b401"
    triples = Counter(text[i:i+3] for i in range(len(text) - 2))
    pairs = Counter(text[i:i+2] for i in range(len(text) - 2))
    return {p+c: round(math.log((triples[p+c]+.3)*29/(pairs[p]+.3*29)), 4)
            for p in (a+b for a in ABC for b in ABC) for c in ABC}


def shuffle(fields, rng):
    # Exchange only whole fields of the same parity and length within the reserve.
    g = fields.copy()
    bins = defaultdict(list)
    for i in range(CUT + 1, len(g) - 1):
        if "?" not in g[i] and g[i-1] != g[i] != g[i+1]:
            bins[len(g[i]), i % 2].append(i)
    for indices in bins.values():
        for i in indices:
            j = rng.choice(indices)
            if i != j and g[j] not in (g[i-1], g[i+1]) and g[i] not in (g[j-1], g[j+1]):
                g[i], g[j] = g[j], g[i]
    return g


fields = groups(DOC)
table = KEY
boundary = 5 * CUT  # opener included, six running counts omitted
assert WIRES[DOC]["order"] == WIRES["378"]["order"] and WIRES[DOC]["fill"] == 1
assert unpack(fields[1:])[2:6] == ("097", "097", "834", "834")


def address(s):
    g, d = map(int, s.split("."))
    return g * 5 + d - 1  # body group 1 follows the opener


positions = [(address(a), address(b)) for a, b, _, _ in decode(DOC)]
count = sum(min(a, b) >= boundary for a, b in positions)
assert count == 56 and sum(min(a, b) < boundary <= max(a, b) for a, b in positions) == 167
assert len(positions) == 417


def score(fields, lm):
    # All preceding letters give context. Only wholly held pairs contribute.
    text = "".join(fields)
    prev = ""
    total = 0.0
    for a, b in positions:
        value = table.get(text[a]+text[b], "?")
        held = min(a, b) >= boundary
        if not value.isalpha():
            prev = ""
            if held:
                total -= 1.5
            continue
        for c in value:
            if held and len(prev) == 2:
                total += lm[prev+c]
            prev = (prev+c)[-2:]
    return total / count


if __name__ == "__main__":
    original = fields.copy()
    for change in RECORD["changes"]:
        j = change["field"] - 1
        assert fields[j] == change["edition"]
        original[j] = change["screen"]
    assert hashlib.sha256(" ".join(original).encode()).hexdigest() == RECORD["screen_sha256"]
    lm = model(Path(sys.argv[1]))
    rng = random.Random(20261215)
    value = score(fields, lm)
    draws = RECORD["fixed_route"]["draws"]
    # The target's pair model scores the whole wire, separately from the held statistic.
    matrix = score_table()

    def mean(data):
        text = "".join(data)
        z = np.array([100, 100] + [int(text[a]+text[b]) for a, b in positions])
        return matrix[z[:-2], z[1:-1], z[2:]].mean(dtype="f8")

    null, full = [], []
    for _ in range(draws):
        other = shuffle(fields, rng)
        null.append(score(other, lm))
        full.append(mean(other))
    test = WIRES[DOC]["test"]
    assert abs(mean(fields) - float(test["mean"])) < 1e-8
    assert abs(max(full) - float(test["high"])) < 1e-8
    observed = mean(fields)
    assert sum(x >= observed for x in full) == int(test["ge"])
    hits = sum(v >= value - 1e-10 for v in null)
    print(DOC, count, "wholly held pairs", round(value, 5), hits, "/", draws, "max", round(max(null), 5))
    assert hits == RECORD["fixed_route"]["held_ge"] == 0 and round(value, 4) == RECORD["fixed_route"]["score"]
