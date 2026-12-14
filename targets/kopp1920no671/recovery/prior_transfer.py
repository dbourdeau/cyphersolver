#!/usr/bin/env python3
"""Count fixed anchors under three previously published SALAMBO column orders."""
import csv
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent
ANCHORS = ("PROSIT", "SOOBSCITQ", "ZASHIFROVANA", "NEOBHODIMOSTI", "POEZDK")


def main():
    sibling = Path(sys.argv[1]) / "targets" / "kopp1920"
    orders = json.loads((sibling / "keys.json").read_text())
    orders["6645"] = json.loads((sibling / "frozen" / "key.json").read_text())
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("published_order", "layout", "width", "cells", *ANCHORS))
    for order_id in ("6208", "6644", "6645"):
        order = orders[order_id]["readout_order_zero_based"]
        width = len(order)
        assert sorted(order) == list(range(width))
        for layout, name in (("fitted", "fit-input.txt"), ("full", "ink.txt")):
            wire = (TARGET / "frozen" / name).read_text().strip()
            cells = [slot for column in order for slot in range(column, len(wire), width)]
            projection = [""] * len(wire)
            for pos, char in zip(cells, wire):
                projection[pos] = char
            projection = "".join(projection)
            assert "".join(projection[pos] for pos in cells) == wire
            writer.writerow((order_id, layout, width, len(wire),
                             *(projection.count(anchor) for anchor in ANCHORS)))


if __name__ == "__main__":
    main()
