from pathlib import Path
import csv

folder = Path(__file__).resolve().parent
with (folder / "INDEPENDENT_KEY.tsv").open(encoding="utf-8") as source:
    key = {row["glyph"]: row["reading"] for row in csv.DictReader(source, delimiter="\t")}

lines = (folder / "COLD.txt").read_text().splitlines()
for number, line in enumerate(lines, 1):
    decoded = "".join(key.get(glyph, "*" if glyph.isalnum() else glyph) for glyph in line)
    print(f"{number:02d}  {decoded}")
