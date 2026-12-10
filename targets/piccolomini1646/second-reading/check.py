"""Replay the selected passages using the project's frozen key and reading conventions."""
import csv
from collections import Counter
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "scripts"))
from decrypt import dec_word, load_key
from reading import check_unit

key = load_key(ROOT / "key_frozen.tsv")
bad = 0
words = Counter()
repairs = Counter()
print("frame", "lines", "key_output", "reading_check", sep="\t")
with (HERE / "passages.tsv").open(encoding="utf-8") as source:
    for row in csv.DictReader(source, delimiter="\t"):
        signs = row["signs"].replace("|", "").replace(" ", "")
        decoded = dec_word(signs, key)
        ok, kind, _, _ = check_unit(row["marked_italian"], decoded)
        print(row["frame"], row["lines"], decoded, kind, sep="\t")
        units = row["marked_italian"].split("_")
        words[row["frame"]] += len(units)
        repairs[row["frame"]] += sum("{" in unit for unit in units)
        bad += not ok
for frame, total in words.items():
    print(f"{frame}: {total} proposed words, {repairs[frame]} with explicit repairs", file=sys.stderr)
sys.exit(bool(bad))
