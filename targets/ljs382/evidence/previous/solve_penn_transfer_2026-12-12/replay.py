#!/usr/bin/env python3
"""Apply the archived lookup through the shape crosswalk without changing it."""

import csv
import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
KEY_PATH = HERE.parent / "solve_latin_colophons_2026-12-12" / "PENN57R_KEY.tsv"
KEY_SHA256 = "e7c27806e2382355a40453a9f2721861c0641153fa9ba0c198cffeb9a7003818"


def rows(path):
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def main():
    assert hashlib.sha256(KEY_PATH.read_bytes()).hexdigest() == KEY_SHA256
    frozen_key = {row["glyph"]: row["letter"] for row in rows(KEY_PATH)}
    crosswalk = {row["glyph"]: row["prior_glyph"] for row in rows(HERE / "CROSSWALK.tsv")}
    overlay = {row["glyph"]: row["letter"] for row in rows(HERE / sys.argv[1])}
    fragments = rows(HERE / "LITERAL.tsv")
    print("ref\tbase_bodies\tassigned\tleft_to_right\tright_to_left_within_run")
    for row in fragments:
        bodies = [g for g in row["glyphs_left_to_right"].split() if crosswalk[g] != "-"]
        letters = "".join(overlay.get(g, frozen_key.get(crosswalk[g], "?")) for g in bodies)
        print(row["ref"], len(bodies), len(bodies) - letters.count("?"), letters, letters[::-1], sep="\t")


if __name__ == "__main__":
    main()
