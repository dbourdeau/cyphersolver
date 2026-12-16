"""Validate the cold segmentation and print all spans or only exact lexical spans."""
from collections import Counter
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def main():
    with (HERE / "COLD_SPANS.tsv").open(encoding="utf-8") as source:
        rows = list(csv.DictReader(source, delimiter="\t"))
    projected = (HERE / "COLD_INPUT.txt").read_text().strip()
    assert len(projected) == 734
    assert "".join(row["projection"] for row in rows) == projected
    classes = {"exact", "restored", "open", "separator", "control", "restored_control"}
    assert all(row["status"] in classes for row in rows)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("span", "first", "last", "projection", "status", "russian_or_proposal"))
    previous = 0
    for number, row in enumerate(rows, 1):
        text = row["projection"]
        last = previous + len(text)
        status = row["status"]
        if sys.argv[1:] != ["--exact"] or status == "exact":
            writer.writerow((number, previous + 1, last, text, status, row["russian_or_proposal"]))
        previous = last
    print("spans", Counter(row["status"] for row in rows), file=sys.stderr)
    print("positions", Counter({
        status: sum(len(row["projection"]) for row in rows if row["status"] == status)
        for status in sorted(classes)
    }), file=sys.stderr)


if __name__ == "__main__":
    main()
