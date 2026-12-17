"""Recover a decimal key from vertical accounts. Python 3, no dependencies."""

import csv
from collections import Counter
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
# In each tuple the last line is the sum of the others. Reorder subtractions.
FIT = (
    ("T.P1", "T.P2", "T.P3", "T.P4"),
    ("S.U1", "S.U2", "S.U3"),
    ("M.U1", "M.U2", "M.U3"),
    ("T.U1", "T.U2", "T.U3"),
    ("M.02", "M.03", "M.01"),
    ("S.12", "S.13", "S.11"),
)
CHECK = (
    ("S.14", "S.15", "S.16"),  # first = sum of rest
    ("M.08", "M.06", "M.07"),
    ("M.14", "M.15", "M.16"),
    ("T.04", "T.01", "T.02", "T.03"),
    ("T.06", "T.04", "T.05"),
    ("T.11", "T.12", "T.13"),
    ("M.12", "S.09", "M.13"),
    ("M.14", "S.11", "M.13"),
    ("T.11", "M.14", "T.10"),
)
# Omit the check involving S.11, which was used in FIT. Ordering only
# affects the cost of the search. No recovered values are passed in.
DISJOINT = tuple((*CHECK[i][1:], CHECK[i][0]) for i in (6, 8, 5, 2, 4, 0, 1, 3))


def table(filename):
    with (HERE / filename).open(encoding="utf-8") as f:
        yield from csv.DictReader(f, delimiter="\t")


def source():
    rows = {}
    for rec in table("transcription.tsv"):
        leaf, name = rec["line"].split(".", 1)
        assert leaf == "n1" and name not in rows
        rows[name] = rec["signs"].split()
    return rows


def equation(rows, names):
    """Integer coefficients of sign values, from actual digit positions."""
    weights = Counter()
    for name in names:
        direction = -1 if name == names[-1] else 1
        for pos, sign in enumerate(reversed(rows[name])):
            assert "?" not in sign, (name, sign)
            weights[sign] += direction * 10**pos
    return weights


def solve(rows, equations=FIT, verbose=False):
    """Enumerate all digit functions. No all-different rule or leading-zero ban."""
    candidates = [{}]
    for names in equations:
        eq = equation(rows, names)
        out = []
        for key in candidates:
            fresh = sorted(eq.keys() - key.keys(), key=lambda s: abs(eq[s]))
            fixed = sum(key[s] * eq[s] for s in eq.keys() & key.keys())
            if not fresh:
                if fixed == 0:
                    out.append(key)
                continue
            # One linear equation. Determine the last new sign by division
            # if it has a nonzero coefficient. Keep zero-weight signs free.
            pivot = fresh.pop() if eq[fresh[-1]] else None
            for values in product(range(10), repeat=len(fresh)):
                residual = -fixed - sum(eq[s] * d for s, d in zip(fresh, values))
                if pivot is None:
                    if residual == 0:
                        out.append({**key, **dict(zip(fresh, values))})
                else:
                    d, rem = divmod(residual, eq[pivot])
                    if rem == 0 and 0 <= d <= 9:
                        out.append({**key, **dict(zip(fresh, values)), pivot: d})
        candidates = out
        if verbose:
            print(
                " + ".join(names[:-1]),
                "=",
                names[-1],
                "->",
                len(out),
                "assignments on",
                len(out[0]) if out else 0,
                "signs (including all-zero)",
            )
    return [k for k in candidates if any(k.values())]


def decode(row, key):
    return "".join(str(key.get(s, "?")) for s in row)


def verify(rows, key):
    for total, *terms in CHECK:
        expected = int(decode(rows[total], key))
        parts = [int(decode(rows[name], key)) for name in terms]
        assert sum(parts) == expected, (total, parts, expected)
        print(total, "=", " + ".join(map(str, parts)), "=", expected)


if __name__ == "__main__":
    rows = source()
    (key,) = solve(rows, verbose=True)
    assert key == {r["sign"]: int(r["digit"]) for r in table("key.tsv")}
    print(key)
    verify(rows, key)
    assert set(sum(FIT, ())).isdisjoint(sum(DISJOINT, ()))
    (other,) = solve(rows, DISJOINT)
    assert set(key) - set(other) == {")"}
    assert all(key[s] == d for s, d in other.items())
    print("Disjoint lower rows alone give the same 13 values.")
