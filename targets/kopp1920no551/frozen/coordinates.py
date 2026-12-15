"""Project the frozen segmentation onto every character of the chosen trial."""
from collections import Counter
import csv
from pathlib import Path

here = Path(__file__).resolve().parent
trial = (here / "trial_field6.txt").read_text().strip()
with (here / "blind_tokens.tsv").open(newline="") as stream:
    rows = list(csv.DictReader(stream, delimiter="\t"))
assert "".join(row["raw"] for row in rows) == trial
counts = Counter(row["class"] for row in rows)
characters = Counter()
start = 1
with (here / "positions.tsv").open("w", newline="") as stream:
    writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
    writer.writerow(("start", "end", "class", "raw", "reading", "alternative_or_reason"))
    for row in rows:
        width = len(row["raw"])
        end = start + width - 1
        writer.writerow((start, end, row["class"], row["raw"], row["reading"], row["alternative_or_reason"]))
        characters[row["class"]] += width
        start = end + 1
print(f"All {len(trial)} characters assigned to exact positional spans.")
for kind, name in (("L", "literal"), ("S", "supported"), ("U", "uncertain/unlocated"),
                   ("B", "boundary"), ("R", "residue")):
    print(f"{name}: {counts[kind]} spans, {characters[kind]} characters")
print(f"Word-slot denominator: {sum(counts[kind] for kind in 'LSU')}")
