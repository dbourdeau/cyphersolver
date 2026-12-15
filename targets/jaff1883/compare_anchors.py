"""Compare fixed agreement-map anchors against two unrelated historical charts."""
from collections import Counter
import csv
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ANCHORS = {"13", "28", "29", "37", "49", "63", "73", "86", "99"}


def records(name):
    with (HERE / name).open(newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def main():
    common = {
        row["code"]: row["candidate"]
        for row in records("combined-map.tsv")
        if row["support"] == "both wires"
    }
    samples = records("external-anchors.tsv")
    assert len(samples) == 18
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("chart", "code", "jaff", "external", "result"))
    for chart in ("1877", "1887"):
        rows = [row for row in samples if row["chart"] == chart]
        assert {row["code"] for row in rows} == ANCHORS
        results = Counter()
        for row in rows:
            jaff, external = common[row["code"]], row["published_value"]
            assert (row["status"] == "read") == bool(external)
            result = "unscored" if not external else "match" if external == jaff else "mismatch"
            writer.writerow((chart, row["code"], jaff, external, result))
            results[result] += 1
        assert results == {"mismatch": 7, "unscored": 2}


if __name__ == "__main__":
    main()
