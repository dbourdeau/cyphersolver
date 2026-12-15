"""Check the two z shapes on 207r.5 against the scan and French usage."""
import csv
import json
from pathlib import Path
import re
import sys
import unicodedata
from collections import Counter

from PIL import Image

BASE = Path(__file__).resolve().parent
# First sign, labels, top, bottom (exclusive), x inside each whitespace.
# Coordinates in the half-size scan, with 2900 subtracted from x.
SITES = [
    (2, 19, "12", 1158, 1189, (668, 693, 727)),
    (5, 26, "z z", 1352, 1390, (1096, 1141, 1181)),
    (13, 13, "33", 1960, 2003, (613, 653, 687)),
    (2, 37, "z", 1142, 1178, (1299, 1332)),
]


def gaps(path):
    with (BASE / "lines.tsv").open(encoding="utf8") as f:
        rows = {int(r["line"]): r["signs"].split() for r in csv.DictReader(f, delimiter="\t")}
    with Image.open(path) as scan:
        page = scan.convert("L")
    for line, pos, label, top, bottom, centres in SITES:
        assert rows[line][pos-1:pos-1+len(label.split())] == label.split()
        for cutoff in (140, 160, 180, 200):
            widths = []
            for x in centres:
                def edge(direction):
                    for step in range(40):
                        col = 2900 + x + direction * step
                        if page.crop((col, top, col+1, bottom)).getextrema()[0] < cutoff:
                            return step
                    raise ValueError("Missing edge")
                widths.append(edge(-1) + edge(1) - 1)
            print(line, pos, label, cutoff, widths)


def usage(folder):
    sources = json.loads((BASE.parents[2] / "lang/sources.json").read_text())
    counts = Counter()
    pattern = re.compile(r"\bqu\W+il[sz]\W+[iy]\W+(\w+)\W+(\w+)")
    for name in sources["fr-henri4"]["ia"]:
        raw = (folder / (name + "_djvu.txt")).read_text(encoding="utf8")
        text = unicodedata.normalize("NFD", raw.lower().replace("ſ", "s"))
        text = "".join(c for c in text if not unicodedata.combining(c))
        for match in pattern.finditer(text):
            counts[match[1]] += 1
            print(name, text.count("\n", 0, match.start())+1, *match.groups())
    print(sum(counts.values()), counts)


if __name__ == "__main__":
    gaps(Path(sys.argv[1]))
    usage(Path(sys.argv[2]))
