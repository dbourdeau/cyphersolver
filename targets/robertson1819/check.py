"""Check the coded section against the separate transcription and journal crib."""
from collections import Counter
from pathlib import Path
import re

root = Path(__file__).parent
rows = {}
for line in (root / "groups.txt").read_text().splitlines():
    if line and not line.startswith("#"):
        label, *cells = line.split()
        rows[label] = cells
groups = [g for row in rows.values() for g in row if g != "-"]
assert groups == re.findall(r"\[(\d+\??)\]", (root / "reading.md").read_text(encoding="utf-8"))
from compare import read_rows
journal = [g.rstrip("?") for g in read_rows("parallels.txt")["J67-Mar19"]]
counts = Counter(g.rstrip("?") for g in groups)
print(len(groups), "tokens,", len(counts), "types on preferred readings")
print("Repeated:", {k:v for k,v in counts.items() if v > 1})
print("19 March overlap:", sorted(set(journal).intersection(counts)))
print("Conditional:", rows["09"], "vs third column:", [rows[i][2] for i in ("04","05","06")])
# Same-size control: a hidden roster assigns unique names to the twelve cells.
# Exchange two names that have no other occurrence. The observable text is identical.
positions = [g for i in ("05","06","07","08") for g in rows[i] if g != "-"]
assert len(set(positions)) == 12
key = dict(zip(positions, "ABCDEFGHIJKL"))
def observe(k):
    # Compare a roster by post (without ordering within a post), plus prose.
    def read(g):
        return k.get(g.rstrip("?"), g)
    roster = [sorted(read(rows[i][c]) for i in ("05","06","07","08"))
              for c in range(5)]
    prose = [read(g) for i in rows if int(i) >= 9 for g in rows[i]]
    return roster, prose

baseline = observe(key)
key["183"], key["184"] = key["184"], key["183"]
assert observe(key) == baseline
print("Swapped 183 and 184: same post membership and prose.")
key["170"], key["167"] = key["167"], key["170"]
assert observe(key)[0] == baseline[0] and observe(key)[1] != baseline[1]
print("Swapped 170 and 167: same membership but changed accounts reference.")

# Candidate readings are intentionally separate from the diplomatic text.
import csv
with (root / "key.csv").open(encoding="utf-8-sig", newline="") as f:
    candidates = list(csv.DictReader(f))
assert len({r["group"] for r in candidates}) == len(candidates)
for r in candidates:
    assert r["group"] in counts and r["status"] in {"probable", "verified"}
    assert r["source"] and r["candidate"]
    print(r["group"], r["candidate"], r["status"],
          [i for i, cells in rows.items() if r["group"] in cells])
for status in ("verified", "probable"):
    n = sum(counts[r["group"]] for r in candidates if r["status"] == status)
    print(f"{status}: {n}/{len(groups)} ({n/len(groups):.1%})")

# Even under the favourable assumption that independent sources gave us the
# names per post and the order of every repeated or externally attested name,
# test all permutations of names never otherwise seen in the selected runs.
from itertools import permutations, product
from math import ceil
others = {g.rstrip("?") for row in read_rows("parallels.txt").values() for g in row}
singletons = [[rows[i][c] for i in ("05", "06", "07", "08")
               if rows[i][c] != "-" and counts[rows[i][c]] == 1
               and rows[i][c] not in others] for c in range(5)]
swappable = [col for col in singletons if len(col) > 1]
key = dict(zip(positions, "ABCDEFGHIJKL"))
reference = observe(key)
variants = set()
for order in product(*(permutations(col) for col in swappable)):
    alt = key.copy()
    for col, perm in zip(swappable, order):
        for old, new in zip(col, perm):
            alt[old] = key[new]
    assert observe(alt) == reference
    variants.add(tuple(alt[n] for n in positions))
ambiguous = [n for i, n in enumerate(positions) if len({v[i] for v in variants}) > 1]
print("Within-post swaps", swappable, "distinct rosters", len(variants))
print("Variable staff codes", ambiguous, "minimum for 95%:", ceil(.95*len(groups)))
assert {tuple(c) for c in swappable} == {("164","253"), ("167","185"),
                                        ("165","169"), ("183","184")}
assert len(variants) == 16 and len(ambiguous) == 8
# A disputed March figure has also been read as 185. Fix that code too.
fixed = {v for v in variants if v[positions.index("185")] == key["185"]}
assert len(fixed) == 8
print("With 185 fixed as well:", len(fixed), "rosters")
