"""Counts of words.tsv: key alone, key or period decipherment, and the control draw. Usage: python count.py"""
import csv, pathlib, random

rows = list(csv.DictReader(open(pathlib.Path(__file__).with_name("words.tsv"), encoding="utf-8"), delimiter="\t"))
n = len(rows)
key = [r for r in rows if r["decision"] == "key"]
by = {g: sum(r["group"] == g and r["decision"] == "gloss" for r in rows) for g in "ABC"}


def show(label, k):
    print(f"{label:<28}{k:>4} of {n}  {100 * k / n:.1f}%")


show("key alone", len(key))
for groups in ("A", "AB", "AC", "ABC"):
    show("key or gloss, " + "+".join(groups), len(key) + sum(by[g] for g in groups))
print("open:", ", ".join(r["reading"] for r in rows if r["decision"] == "open"))
draw = random.Random(20261230).sample([int(r["n"]) for r in key], 20)
assert sorted(draw) == sorted(int(r["n"]) for r in rows if r["control"])
print("control: same word in the gloss,", sum(bool(r["gloss"]) and not r["note"] for r in rows if r["control"]), "of", len(draw))
print("all words given by the key: same", sum(not r["note"] for r in key), "| spelling differs",
      sum(r["note"] == "spelling differs" for r in key), "| not in the gloss", sum(r["note"].startswith("not in") for r in key))
