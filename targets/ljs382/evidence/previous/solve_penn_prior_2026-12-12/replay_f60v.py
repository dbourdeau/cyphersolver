"""Compare the later folio with the unchanged earlier Penn lookup."""
from csv import DictReader
from pathlib import Path

BASE = Path(__file__).resolve().parent
KEY = BASE.parent / "solve_latin_colophons_2026-12-12" / "PENN57R_KEY.tsv"

with KEY.open(encoding="utf-8") as source:
    key = {row["glyph"]: row["letter"] for row in DictReader(source, delimiter="\t")}

total = exact = unresolved = 0
with (BASE / "F60V_GLYPHS.tsv").open(encoding="utf-8") as source:
    for row in DictReader(source, delimiter="\t"):
        words = row["glyphs"].split(" / ")
        observed = " ".join("".join(key[g] for g in word.split()) for word in words)
        expected = row["reading"]
        assert list(map(len, observed.split())) == list(map(len, expected.split()))
        pairs = list(zip(observed.replace(" ", ""), expected.replace(" ", "")))
        agree = sum(a == b for a, b in pairs)
        unresolved += sum(a == "?" for a, _ in pairs)
        exact += agree
        total += len(pairs)
        print(row["passage"], observed, expected, f"{agree}/{len(pairs)}", sep="\t")

print(f"{exact}/{total} exact glyph values; {unresolved} unmapped; {total-exact-unresolved} mapped differently.")
assert (exact, total, unresolved) == (20, 23, 1)
