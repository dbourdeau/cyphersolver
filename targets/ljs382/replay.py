#!/usr/bin/env python3
"""Reproduce the sampled new leaves with the earlier lookup and the G proposal."""

import csv
import hashlib
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parent / "evidence"
PRIOR = BASE / "previous"
KEY = PRIOR / "solve_latin_colophons_2026-12-12" / "PENN57R_KEY.tsv"
CROSSWALK = PRIOR / "solve_penn_transfer_2026-12-12" / "CROSSWALK.tsv"
KEY_SHA256 = "e7c27806e2382355a40453a9f2721861c0641153fa9ba0c198cffeb9a7003818"


def rows(path):
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def main():
    assert hashlib.sha256(KEY.read_bytes()).hexdigest() == KEY_SHA256
    key = {row["glyph"]: row["letter"] for row in rows(KEY)}
    bridge = {row["glyph"]: row["prior_glyph"] for row in rows(CROSSWALK)}
    bridge.update({"PL": "lefttail", "OR": ""})
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("ref", "bodies", "image_status", "unchanged", "s6_equals_g", "forced_oval_equals_g"))
    for row in rows(BASE / "new" / "NEW_LITERAL.tsv"):
        glyphs = [g for g in row["glyphs_left_to_right"].split() if bridge[g] != "-"]
        strict = [key.get(bridge[g], "?") for g in glyphs]
        with_g = ["G" if g == "S6" else letter for g, letter in zip(glyphs, strict)]
        forcing_oval = ["G" if g == "OR" else letter for g, letter in zip(glyphs, with_g)]
        sensitivity = "".join(forcing_oval) if "OR" in glyphs else ""
        writer.writerow((row["ref"], len(glyphs), row["image_status"], "".join(strict),
                         "".join(with_g), sensitivity))


if __name__ == "__main__":
    main()
