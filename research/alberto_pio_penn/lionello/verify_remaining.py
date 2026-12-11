"""Verify the additional witness comparisons against the source table and initial 19."""
from collections import Counter
import csv
from pathlib import Path

here = Path(__file__).resolve().parent

def read(name):
    with (here / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))

def position(row):
    return (row["cipher_line"], row["word"])

original = {(r["line"], r["word"]): r for r in read("1516_words.tsv") if r["class"] == "U"}
first = {position(r) for r in read("MAY_WITNESS.tsv")}
remaining = read("MAY_REMAINING.tsv")
assert len(original) == 51 and len(first) == 19 and len(remaining) == 32
assert {position(r) for r in remaining} == original.keys() - first
counts = Counter()
for row in remaining:
    previous = original[position(row)]
    assert (previous["cipher"], previous["strict"]) == (row["original_shape_string"], row["original_strict_reading"])
    assert row["witness_status"] in ("matched", "uncertain", "no separate counterpart")
    assert row["clear_digital_page"] in ("257", "258", "257–258")
    assert row["witness_cue"] and row["scope"]
    if row["witness_status"] == "matched":
        assert row["clear_reading"]
    counts[row["witness_status"]] += 1
print(f"All 51 positions compared: {len(first) + counts['matched']} matched, "
      f"{counts['uncertain']} uncertain, {counts['no separate counterpart']} without a separate counterpart.")
