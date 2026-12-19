"""Replay the manuscript rows and continuous stream of the independent transcription."""

import argparse
from pathlib import Path
import re

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--ledger", action="store_true")
args = parser.parse_args()
path = Path(__file__).with_name("11115.rows")
rows = [line.split() for line in path.read_text().splitlines()]
assert [len(row) for row in rows] == [5, 6, 6, 6, 6, 6, 6, 6, 6, 2]
assert all(re.fullmatch("[A-Z?]{5}", group) for row in rows for group in row)

if args.ledger:
    print("pdf_page\tbody_row\tfirst_group\tlast_group\tstart\tend\tliteral")
    previous_groups = 0
    for row_index, row in enumerate(rows, 1):
        page = 19 if row_index <= 3 else 20
        physical_row = row_index if page == 19 else row_index - 3
        end_group = previous_groups + len(row)
        print(
            page, physical_row, previous_groups + 1, end_group,
            previous_groups * 5 + 1, end_group * 5, " ".join(row), sep="\t"
        )
        previous_groups = end_group
else:
    print("".join(group for row in rows for group in row))
