"""Replay the annotated number groups in two local Taylor Editions TEI files."""
import argparse
import csv
from pathlib import Path
import re
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent


def rows(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def manuscript_groups(path):
    body = ET.parse(path).find(".//{*}body")
    if body is None:
        raise ValueError(f"{path} lacks a TEI body")
    folio = None
    line = 1

    def walk(node, cancelled=False):
        nonlocal folio, line
        tag = node.tag.rsplit("}", 1)[-1]
        if tag == "rdg" and node.get("wit") != "#base":
            return
        if tag == "pb":
            folio, line = node.get("n"), 1
        if tag == "lb":
            line += 1
        cancelled = cancelled or tag == "del"
        if tag == "seg" and node.get("type") == "ciphernumber":
            yield folio, str(line), "cancelled" if cancelled else "standing", "".join(node.itertext()).strip()
            return
        # Oxford records the reiterated assignments in the deletion as plain digits.
        if cancelled:
            for group in re.findall(r"\b\d+\b", node.text or ""):
                yield folio, str(line), "cancelled", group
        for child in node:
            yield from walk(child, cancelled)
            if cancelled:
                for group in re.findall(r"\b\d+\b", child.tail or ""):
                    yield folio, str(line), "cancelled", group

    return list(walk(body))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("august", type=Path)
    parser.add_argument("september", type=Path)
    args = parser.parse_args()
    key = {r["group"]: r["reading"] for r in rows(HERE / "key.tsv")}
    for name, path in [("d5", args.august), ("d10", args.september)]:
        ledger = rows(HERE / f"{name}.tsv")
        expected = [(r["folio"], r["xml_line"], r["status"], r["group"]) for r in ledger]
        if manuscript_groups(path) != expected or any(key[r["group"]] != r["reading"] for r in ledger):
            raise ValueError(f"{name}: the edition, alignment or key differs")
        print(f"{name}: {len(ledger)} occurrences match")


if __name__ == "__main__":
    main()
