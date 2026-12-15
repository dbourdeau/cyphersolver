"""Recheck the local split and fixed-route control. Pass DVP III.txt (pdftotext -layout)."""
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import random
import sys

from replay import D, key, tape, tsv

DOC = "9025"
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


fields = tape(DOC)
if fields[-2:] == ["3399", "33"]:
    fields[-2:] = ["339933"]  # The physical sheet has a single final field.
table = key["map"]
boundary = 4 * CUT
positions = [(i, i+1) for i in range(2, len("".join(fields))-1, 4)]
count = sum(a >= boundary for a, b in positions)
rows = [r for r in tsv(D / "words.tsv") if r["doc"] == DOC]
for kind in ("strict", "rare"):
    assert [r["mechanical"] for r in rows if r["status"] == kind and int(r["first"]) > CUT] == RECORD["held_"+kind]
assert count == RECORD["screen"]["held_units"]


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
    null = [score(shuffle(fields, rng), lm) for _ in range(draws)]
    hits = sum(v >= value - 1e-10 for v in null)
    print(DOC, count, "wholly held pairs", round(value, 5), hits, "/", draws, "max", round(max(null), 5))
    assert hits == RECORD["fixed_route"]["held_ge"] == 0 and round(value, 4) == RECORD["fixed_route"]["score"]
