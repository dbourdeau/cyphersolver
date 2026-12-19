"""Build the continuous cipher and page/line/group ledger from the ink pass."""
import argparse
from collections import Counter
import csv
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def materialize(check):
    with (HERE / "6887-lines.tsv").open(encoding="ascii", newline="") as stream:
        lines = list(csv.DictReader(stream, delimiter="\t"))
    total = 0
    pages = Counter()
    groups = []
    ledger = ["pdf_page\tbody_line\tgroup_on_line\tstart_1based\tend_inclusive\tlength\tgroup"]
    for line in lines:
        for number, group in enumerate(line["groups"].split(), 1):
            assert re.fullmatch(r"[A-Z?]+", group), group
            pages[line["pdf_page"]] += len(group)
            start = total + 1
            total += len(group)
            groups.append(group)
            columns = (line["pdf_page"], line["body_line"], number, start, total, len(group), group)
            ledger.append("\t".join(map(str, columns)))
    outputs = {"6887.txt": "".join(groups) + "\n", "6887-ledger.tsv": "\n".join(ledger) + "\n"}
    for name, content in outputs.items():
        path = HERE / name
        if check:
            assert path.read_text(encoding="ascii") == content, name
        else:
            path.write_text(content, encoding="ascii")
    print(f"Pages {dict(pages)}. {total} positions in {len(groups)} groups. {outputs['6887.txt'].count('?')} masks.")
    print(f"Group lengths: {dict(sorted(Counter(map(len, groups)).items()))}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    materialize(parser.parse_args().check)
