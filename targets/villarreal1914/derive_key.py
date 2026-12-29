"""Build and verify key.tsv for villarreal1914 from the 3x10 permuted-column homophonic grid.

The cipher uses three alphabetical rows of 10 cells (each cell having two homophonic tens-rows)
sharing one column order (units digits 5, 3, 1, 0, 9, 8, 6, 4, 2, 7):

  Row 1 (2x / 7x):  a   b   c   d   e   f   g   h   i   j
  Row 2 (1x / 9x):  k   l  ll   m   n  ñ    o   p   q   r
  Row 3 (4x / 5x): con  s   t   u   v   w   x   y   z  (open)

Row 6x holds word codes: 60 = que (attested in "DEFINITIVAMENTE que pasa").
Two singleton codes appearing in the telegram are left unmapped in key.tsv:
  47 (col 7, row 4x, in cor[r]eos: probable 1-digit slip for 97 = r, or 30th-cell homophone for r)
  69 (col 9, row 6x, in "timbres [?] documentos y correos": unsettled word code, e.g. de / para / y).

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv matches the grid and check all attested codes
"""
import csv, pathlib, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent

COL_ORDER = [5, 3, 1, 0, 9, 8, 6, 4, 2, 7]
ROWS = [
    ((2, 7), ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"]),
    ((1, 9), ["k", "l", "ll", "m", "n", "ñ", "o", "p", "q", "r"]),
    ((4, 5), ["con", "s", "t", "u", "v", "w", "x", "y", "z", None]),
]
EXTRA_WORDS = {
    "60": ("que", "attested", "singleton word code in row 6x: definitivamente que pasa (cf. carranza1914dec 10/50=que)"),
}

def load_tokens():
    import re
    txt = (H / "transcription.txt").read_text(encoding="utf-8")
    lines = [l for l in txt.splitlines() if l.strip() and not l.startswith("#") and not l.startswith("@")]
    s = " ".join(lines)
    s = re.sub(r"\{[^}]*\}", " ", s)
    return s.split()

def build_rows():
    counts = Counter(load_tokens())
    out = []
    for (r1, r2), vals in ROWS:
        for col, val in zip(COL_ORDER, vals):
            if val is None:
                continue
            for r in (r1, r2):
                code = f"{r}{col}"
                n = counts.get(code, 0)
                if n > 0:
                    basis = "attested"
                    note = f"row {r1}x/{r2}x col {col}; {n} occ. in telegram"
                else:
                    basis = "grid order"
                    note = f"row {r1}x/{r2}x col {col}; 0 occ. in telegram (inferred from 3x10 grid)"
                out.append((code, val, basis, note))
    for code, (val, basis, note) in EXTRA_WORDS.items():
        out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out

def format_tsv(rows):
    lines = [
        "# Homophonic 3x10 permuted-column table (cols 5,3,1,0,9,8,6,4,2,7; row pairs 2x/7x, 1x/9x, 4x/5x) plus word code 60=que.",
        "# Codes 47 (cor[r]eos: likely 1-digit slip for 97=r) and 69 (timbres [?] documentos: unsettled word code) are left unmapped.",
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
        print(f"key.tsv ok: {len(rows)} entries ({len(att)} attested in telegram, {len(rows)-len(att)} grid-inferred; 47 and 69 open).")
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
