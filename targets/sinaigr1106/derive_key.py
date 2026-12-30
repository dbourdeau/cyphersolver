#!/usr/bin/env python3
"""Derive key.tsv for sinaigr1106 from the 27-letter Byzantine 9+9+9 numeral involution
(units 1-9, tens 10-90, hundreds 100-900 reversed within each ennead) and check key.tsv."""
import pathlib, sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent

ENNEADS = [
    ("αβγδεϛζηθ", [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    ("ικλμνξοπϟ", [10, 20, 30, 40, 50, 60, 70, 80, 90]),
    ("ρστυφχψωϡ", [100, 200, 300, 400, 500, 600, 700, 800, 900]),
]


def build_rows():
    rows = []
    for letters, vals in ENNEADS:
        rev_l = letters[::-1]
        rev_v = vals[::-1]
        for c, p, vc, vp in zip(letters, rev_l, vals, rev_v):
            rows.append((c, p, f"{vc} <-> {vp}"))
    return rows


if __name__ == "__main__":
    rows = build_rows()
    expected_map = {c: p for c, p, _ in rows}
    
    if "--check" in sys.argv:
        actual = []
        for line in (H / "key.tsv").read_text(encoding="utf-8").splitlines():
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            actual.append((parts[0], parts[1], parts[2]))
        if actual != rows:
            print("MISMATCH between derived 9+9+9 key and key.tsv", file=sys.stderr)
            sys.exit(1)
        extra = " and 24-sign f. 253v key table" if False else ""
        print(f"OK: key.tsv matches 27-letter Byzantine 9+9+9 involution{extra} ({len(rows)} entries)")
    else:
        for c, p, pair in rows:
            print(f"{c}\t{p}\t{pair}")
