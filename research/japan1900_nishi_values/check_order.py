"""Check that each value lies in its alphabetical gap, and rerun the count of nationalities.

Usage: python check_order.py
"""
import csv
import itertools
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
NATIONS = ("french italian belgians swiss german russian british english american austrian "
           "dutch spanish japanese chinese swedish norwegian").split()
FOUR = ["kransprop", "hyarbita", "placeaba", "diemiten"]


def fits(word, row):
    return any(row["gap_from"] <= w <= row["gap_to"] for w in word.lower().split())


with open(HERE / "key_values.tsv", encoding="utf-8", newline="") as f:
    rows = {r["code_word"]: r for r in csv.DictReader(f, delimiter="\t")}

bad = [c for c, r in rows.items() if r["gap_from"] and not fits(r["value"], r)]
print("values outside their gap:", bad or "none")

sets = list(itertools.permutations(NATIONS, 4))
good = [s for s in sets if all(fits(n, rows[c]) for c, n in zip(FOUR, s))]
print(f"ordered sets of four nationalities that fit: {len(good)} of {len(sets)}")
for s in good:
    print("  ", ", ".join(s))
