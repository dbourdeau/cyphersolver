"""Fit a binary partition on one face, test adjacent signs on the other.

Run in the Cyphersolver checkout with Python 3. The 734 control uses the
neighboring medici1521 folder. No proposed letter values enter either fit.
"""

import csv
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRIALS = 1999


def table(name):
    with (HERE / name).open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def manuscript():
    families = {p: c["exemplar"] for c in table("concordance.tsv")
                for p in c["checked_positions"].split()}
    signs = table("signs.tsv")
    by_row = defaultdict(list)
    for r in signs:
        if r["surface"] == "candidate":
            by_row[r["face"], int(r["line"])].append(r)

    # Exclude the published comparison spans from both fitting and testing.
    mask = set()
    for s in table("passages.tsv"):
        mask.update((s["face"], int(s["line"]), p)
                    for p in range(int(s["first_position"]), int(s["last_position"]) + 1))
    for s in table("repeats.tsv"):
        rows = by_row[s["face"], int(s["line"])]
        for x in map(int, s["x_centers"].split()):
            r = min(rows, key=lambda r: abs(int(r["x"]) - x))
            mask.add((s["face"], int(s["line"]), int(r["position"])))
    faces = defaultdict(list)
    for (f, n), rows in by_row.items():
        faces[f].append([None if (f, n, int(r["position"])) in mask
                         else families.get(f + str(n) + "." + r["position"])
                         for r in rows])
    return faces["r"], faces["v"]


def control():
    source = HERE.parent / "medici1521" / "transcription-revised.txt"
    rows = []
    for line in source.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\d+\s", line):
            # The editorial brackets delimit manuscript deletions. Null classes
            # are retained, since the same information is unavailable on 733.
            words = re.sub(r"\[[^\]]*\]", "", line).split()[1:]
            rows.append([None if w == "AC" else w for w in words])
    half = len(rows) // 2
    return rows[:half], rows[half:]


def fit(rows):
    edges = Counter(tuple(sorted((a, b))) for row in rows for a, b in zip(row, row[1:])
                    if a is not None and b is not None and a != b)
    names = sorted({s for pair in edges for s in pair})
    graph = defaultdict(dict)
    for (a, b), weight in edges.items():
        graph[a][b] = graph[b][a] = weight
    rng = random.Random(733)
    best_score = -1
    for _ in range(96):
        sides = {n: rng.randrange(2) for n in names}
        order = list(names)
        while True:
            rng.shuffle(order)
            changed = False
            for n in order:
                gain = sum(w if sides[n] == sides[m] else -w for m, w in graph[n].items())
                if gain > 0:
                    sides[n] ^= 1
                    changed = True
            if not changed:
                break
        score = sum(w for (a, b), w in edges.items() if sides[a] != sides[b])
        if score > best_score:
            best_score, best = score, sides
    return best


def measure(train, test):
    sides = fit(train)
    parts = []
    for row in test:
        visible = [i for i, v in enumerate(row) if v in sides]
        bits = [sides[row[i]] for i in visible]
        adjacent = [i for i in range(len(visible) - 1) if visible[i + 1] == visible[i] + 1]
        parts.append((bits, adjacent))
    def count():
        return sum(bits[i] != bits[i + 1] for bits, adjacent in parts for i in adjacent)
    observed = count()
    total = sum(len(adjacent) for _, adjacent in parts)
    rng = random.Random(1522)
    samples = []
    for _ in range(TRIALS):
        for bits, _ in parts:
            rng.shuffle(bits)
        samples.append(count())
    p = (1 + sum(n >= observed for n in samples)) / (TRIALS + 1)
    return f"{observed}/{total} ({observed/total:.3f}), shuffled mean {sum(samples)/TRIALS/total:.3f}, p {p:.4f}"


if __name__ == "__main__":
    for name, halves in (("733 r/v", manuscript()), ("734 first/last", control())):
        a, b = halves
        print(name, "forward", measure(a, b))
        print(name, "reverse", measure(b, a))
