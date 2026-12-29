"""Build and verify key.tsv for valdes1916 ("Clave No 11") from the 3x10 permuted-column homophonic grid.

Clave No 11 uses a 24-letter Spanish alphabet (a-j, l-u, v x y z; omitting ch, k, ll, ñ, w) arranged in
three rows sharing one column permutation (units digits 7, 0, 4, 3, 5, 8, 9, 6, 2, 1):

  Row 1 (1x / 2x):  a   b   c   d   e   f   g   h   i   j
  Row 2 (7x / 8x):  l   m   n   o   p   q   r   s   t   u
  Row 3 (0x):       v   x   y   z

Every attested code in the 69-group telegram matches this grid with zero exceptions (the single slip
82 for 87 in [l]iquidar stays in the same tens-row 8x).

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv against the 3x10 grid
"""
import pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent

COL_ORDER = [7, 0, 4, 3, 5, 8, 9, 6, 2, 1]
ROWS = [
    ((1, 2), ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]),
    ((7, 8), ["l", "m", "n", "o", "p", "q", "r", "s", "t", "u"]),
    ((0,),   ["v", "x", "y", "z", None, None, None, None, None, None]),
]


def load_tokens():
    txt = (H / "transcription.txt").read_text(encoding="utf-8")
    lines = [l for l in txt.splitlines() if l.strip() and not l.startswith("#") and not l.startswith("@")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return s.split()


def build_rows():
    counts = Counter(load_tokens())
    out = []
    for rtuple, vals in ROWS:
        rlabel = "/".join(f"{r}x" for r in rtuple)
        for col, val in zip(COL_ORDER, vals):
            if val is None:
                continue
            for r in rtuple:
                code = f"{r}{col}"
                n = counts.get(code, 0)
                if n > 0:
                    basis = "attested"
                    note = f"row {rlabel} col {col}; {n} occ. in telegram"
                else:
                    basis = "grid order"
                    note = f"row {rlabel} col {col}; 0 occ. in telegram (inferred from 3x10 grid)"
                out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Clave No 11: 3x10 permuted-column homophonic table (cols 7,0,4,3,5,8,9,6,2,1; rows 1x/2x = a-j, 7x/8x = l-u, 0x = v,x,y,z).",
        "cipher\tplain\tbasis\tnote",
    ]
    for code, val, basis, note in rows:
        lines.append(f"{code}\t{val}\t{basis}\t{note}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    tsv = format_tsv(build_rows())
    if "--check" in sys.argv:
        actual = (H / "key.tsv").read_text(encoding="utf-8")
        assert actual == tsv, "key.tsv differs from derive_key.py output"
        rows = build_rows()
        att = [r for r in rows if r[2] == "attested"]
        print(f"key.tsv ok: {len(rows)} entries ({len(att)} attested in telegram, {len(rows)-len(att)} grid-inferred).")
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
