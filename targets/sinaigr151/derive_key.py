#!/usr/bin/env python3
"""Derive key.tsv for sinaigr151 from the 27-letter Byzantine 9+9+9 numeral involution
(units 1-9, tens 10-90, hundreds 100-900 reversed within each ennead), cross-check against
the 24-sign medieval key sequence written beneath the colophon on f. 253v, and check key.tsv."""
import pathlib, sys

sys.stdout.reconfigure(encoding="utf-8")
H = pathlib.Path(__file__).resolve().parent

ENNEADS = [
    ("αβγδεϛζηθ", [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    ("ικλμνξοπϟ", [10, 20, 30, 40, 50, 60, 70, 80, 90]),
    ("ρστυφχψωϡ", [100, 200, 300, 400, 500, 600, 700, 800, 900]),
]

# The 24-sign cipher alphabet written directly beneath the colophon on f. 253v
# maps the 24 ordinary Greek letters (alpha..omega) in exact alphabetical order:
LEAF_PLAIN = list("αβγδεζηθικλμνξοπρστυφχψω")
LEAF_CIPHER = list("θηζϛεγβαϟποξνμλκϡωψχφυτσ")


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
    assert len(LEAF_PLAIN) == 24 and len(LEAF_CIPHER) == 24
    for pl, ci in zip(LEAF_PLAIN, LEAF_CIPHER):
        assert expected_map[ci] == pl, f"f. 253v key table mismatch: {ci}->{pl}"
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
        print(f"OK: key.tsv matches 27-letter Byzantine 9+9+9 involution and 24-sign f. 253v key table ({len(rows)} entries)")
    else:
        for c, p, pair in rows:
            print(f"{c}\t{p}\t{pair}")
