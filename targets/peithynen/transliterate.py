#!/usr/bin/env python3
"""Deterministic Coelbren y Beirdd transliterator for the three museum peithynen objects.

Maps carved geometric glyph codes in each transcription_*.tsv file through its published or
attested Coelbren y Beirdd alphabet table (coelbren_*.tsv) and checks that the output matches
literal_*.txt byte for byte. Pure deterministic script-to-Latin table lookup.
"""
from collections import defaultdict
import csv
import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent

OBJECTS = [
    {
        "slug": "1876",
        "title": "1876 Wrexham Eisteddfod peithynen (PCW 1862)",
        "alphabet": "coelbren_1876.tsv",
        "transcription": "transcription_1876.tsv",
        "literal": "literal_1876.txt",
        "unit_col": "stick",
        "fmt": lambda u, r: f"Stick {u:02d} ({r['photo_stave']}, L{int(r['poem_line']):02d}): ",
        "reconciled_holes": 4,
    },
    {
        "slug": "meirionnydd",
        "title": "Amgueddfa Cymru Meirionnydd peithynen (PCW 24328)",
        "alphabet": "coelbren_meirionnydd.tsv",
        "transcription": "transcription_meirionnydd.tsv",
        "literal": "literal_meirionnydd.txt",
        "unit_col": "face",
        "fmt": lambda u, r: f"Face {u:02d} ({r['photo_stave']}, {r['poem_ref']}): ",
        "reconciled_holes": 4,
    },
    {
        "slug": "talhaiarn",
        "title": "Amgueddfa Cymru twelve-stave peithynen (PCW 576972)",
        "alphabet": "coelbren_talhaiarn.tsv",
        "transcription": "transcription_talhaiarn.tsv",
        "literal": "literal_talhaiarn.txt",
        "unit_col": "face_idx",
        "fmt": lambda u, r: f"Face {u:02d} ({r['photo_stave']}, pips={r['pip_mark']}): ",
        "reconciled_holes": 1,
    },
]


def load_table(name):
    with (HERE / name).open(encoding="utf-8") as fh:
        return {row["glyph"]: row["value"] for row in csv.DictReader(fh, delimiter="\t")}


def transliterate_object(spec):
    table = load_table(spec["alphabet"])
    with (HERE / spec["transcription"]).open(encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    by_unit = defaultdict(lambda: defaultdict(list))
    first_row = {}
    for r in rows:
        u = int(r[spec["unit_col"]])
        first_row.setdefault(u, r)
        by_unit[u][int(r["word_idx"])].append(table[r["glyph"]])
    lines = []
    for u in sorted(by_unit):
        words = ["".join(by_unit[u][wi]) for wi in sorted(by_unit[u])]
        lines.append(spec["fmt"](u, first_row[u]) + " ".join(words))
    return lines, rows


def check():
    for spec in OBJECTS:
        lines, rows = transliterate_object(spec)
        rendered = "\n".join(lines) + "\n"
        lit_path = HERE / spec["literal"]
        expected = lit_path.read_text(encoding="utf-8")
        if rendered != expected:
            raise SystemExit(f"FAIL [{spec['slug']}]: transliterated output differs from {spec['literal']}")
        words = sum(len(ln.split(": ", 1)[1].split()) for ln in lines)
        distinct = len({r["glyph"] for r in rows})
        sure = words - spec["reconciled_holes"]
        pct = 100.0 * sure / words
        sha_t = hashlib.sha256((HERE / spec["transcription"]).read_bytes()).hexdigest()[:16]
        sha_l = hashlib.sha256(lit_path.read_bytes()).hexdigest()[:16]
        print(
            f"PASS [{spec['slug']}]: {len(lines)} faces, {sure}/{words} ({pct:.1f}%) in reconciled transcription, "
            f"{len(rows)} glyphs ({distinct} distinct) | SHA256(tsv)={sha_t}... SHA256(lit)={sha_l}..."
        )


def main():
    if "--check" in sys.argv:
        check()
        return
    for spec in OBJECTS:
        print(f"=== {spec['title']} ===")
        lines, _ = transliterate_object(spec)
        print("\n".join(lines))
        print()


if __name__ == "__main__":
    main()
