"""Check selected No. 33 tokens against the repository key and frozen reading."""
from pathlib import Path
import csv
import hashlib
import re

here = Path(__file__).resolve().parent
with (here.parents[1] / "key.tsv").open() as source:
    key = {r["cipher"]: r["plain"] for r in csv.DictReader(
        (line for line in source if not line.startswith("#")), delimiter="\t")}
assert len(key) == 24
source = here / "cipher_2026-11-12.txt"
assert hashlib.sha256(source.read_bytes()).hexdigest() == "392bcebee4fb8868d1515cea857c3ac588942a5578c24ea1e208581ead8d7d60"
rows = dict(line.split("\t", 1) for line in source.read_text().splitlines() if re.match(r"r\d\d\t", line))
assert list(rows) == [f"r{n:02d}" for n in range(1, 22)]
with (here / "anchors.tsv").open() as table:
    anchors = list(csv.DictReader(table, delimiter="\t"))
for row in anchors:
    words = re.sub(r"\[[^\]]*\]|\{[^}]*\}", "", rows[row["row"]]).split()
    assert row["glyphs"] in words, row
    assert "".join(key.get(c.lower(), "?") for c in row["glyphs"]) == row["literal"], row
assert set(r["entry"] for r in anchors) == set("βγδζ")
print(f"{len(rows)} frozen rows, {len(anchors)} word examples for four verbal matches; 24 unchanged key letters")
print("Alpha is an editorial replacement. Epsilon remains a provisional contextual draft match.")
