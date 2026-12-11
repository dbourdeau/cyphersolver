"""Replay the first and last No. 37 word groups using the published key."""
import csv
from pathlib import Path

here = Path(__file__).resolve().parent
with (here.parents[1] / "key.tsv").open() as stream:
    key = {r["cipher"]: r["plain"] for r in csv.DictReader(
        (line for line in stream if not line.startswith("#")), delimiter="\t")}
assert len(key) == 24
with (here / "alignments.tsv").open() as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
assert [(r["cipher_row"], r["archive_pair"]) for r in rows] == [
    ("L01", "0235R–0703R"), ("L35", "0235R–0704L")]
reading = (here / "READING.md").read_text()
for row in rows:
    words = row["original_tokens"].split()
    assert len(words) == int(row["token_count"])
    literal = " ".join("".join(key[letter] for letter in word) for word in words)
    assert literal == row["fixed_key_literal"], row
    assert literal in reading and row["clear_copy"] in reading, row
print("Two manuscript alignments, five inherited tokens, 24 unchanged key letters.")
print("Contemporary clear-copy closing: Syndicus Mindensis à Salvio.")
