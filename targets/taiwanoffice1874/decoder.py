#!/usr/bin/env python3
"""Replay explicit Japanese telegraph groups under one documented table layer."""
import argparse
import csv
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIGITS = str.maketrans("〇零一二三四五六七八九", "00123456789")
ERAS = ("april", "august", "september")
BASE_DIR = ROOT / "key"


def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def load():
    august = {}
    letters = {}
    for filename in ("waseda_numeric.tsv", "waseda_mixed.tsv"):
        for column in rows(BASE_DIR / filename):
            head = column["heading"]
            if column.get("latin"):
                letters[column["latin"]] = head
            for row in "123456789":
                if column[row]:
                    august[head + row] = column[row]

    april = {}
    with (BASE_DIR / "april_db_grid.tsv").open(encoding="utf-8") as stream:
        for line in stream:
            if line.strip() and not line.startswith("#"):
                group, literal, _ = line.rstrip("\n").split("\t")
                april[group] = literal

    september = dict(august)
    seen = set()
    for change in rows(BASE_DIR / "amendments.tsv"):
        group = change["coordinate"]
        if group in seen or september.get(group) != change["old_value"]:
            raise ValueError(f"Revision does not match the base: {change}")
        seen.add(group)
        if change["status"] == "adopted":
            september[group] = change["new_value"]
        elif change["status"] != "withdrawn":
            raise ValueError(f"Unknown amendment status: {change}")
    return dict(april=april, august=august, september=september), letters


def coordinate(written, letters):
    group = unicodedata.normalize("NFKC", written.strip()).translate(DIGITS)
    if len(group) != 2 or not re.fullmatch(r"[0-9A-Zァ-ヺ子][0-9]", group, re.IGNORECASE):
        raise ValueError(f"Expected one two-sign code group, got {written!r}")
    head = group[0].upper()
    return letters.get(head, "ネ" if head == "子" else head) + group[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("era", choices=ERAS)
    parser.add_argument("groups", nargs="+")
    args = parser.parse_args()
    tables, letters = load()
    for written in args.groups:
        group = coordinate(written, letters)
        print(written, group, tables[args.era].get(group, "—"), sep="\t")


if __name__ == "__main__":
    main()
