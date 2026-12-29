"""Build and verify key.tsv for valdes1916 ("Clave No 11") from the 3x10 permuted-column homophonic grid.

Clave No 11 uses a 24-letter Spanish alphabet (a-j, l-u, v x y z; omitting ch, k, ll, ñ, w) arranged in
three rows sharing one column permutation (units digits 7, 0, 4, 3, 5, 8, 9, 6, 2, 1):

  Row 1 (1x / 2x):  a   b   c   d   e   f   g   h   i   j
  Row 2 (7x / 8x):  l   m   n   o   p   q   r   s   t   u
  Row 3 (0x):       v   x   y   z

Two singleton codes outside the letter rows (36 and 44, in Document 2) are left unmapped/open.
Every letter-row code across both telegrams (69/69 in Document 1, 40/40 in Document 2) matches this
grid; Document 2 independently confirms four cells that were unattested in Document 1 (13=d, 19=g,
70=m, 72=t).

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


def load_doc_counts():
    txt = (H / "transcription.txt").read_text(encoding="utf-8")
    parts = re.split(r"^@(.+)$", txt, flags=re.M)[1:]
    out = {}
    for doc, chunk in zip(parts[0::2], parts[1::2]):
        lines = [l for l in chunk.splitlines() if l.strip() and not l.startswith("#")]
        s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
        out[doc] = Counter(s.split())
    return out


def build_rows():
    dc = load_doc_counts()
    c1 = dc["182 p. 205-206"]
    c2 = dc["183 p. 61"]
    out = []
    for rtuple, vals in ROWS:
        rlabel = "/".join(f"{r}x" for r in rtuple)
        for col, val in zip(COL_ORDER, vals):
            if val is None:
                continue
            for r in rtuple:
                code = f"{r}{col}"
                n1, n2 = c1.get(code, 0), c2.get(code, 0)
                n = n1 + n2
                if n > 0:
                    basis = "attested"
                    where = []
                    if n1: where.append(f"t1:{n1}")
                    if n2: where.append(f"t2:{n2}")
                    note = f"row {rlabel} col {col}; {n} occ. ({', '.join(where)})"
                else:
                    basis = "grid order"
                    note = f"row {rlabel} col {col}; 0 occ. (inferred from 3x10 grid)"
                out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Clave No 11: 3x10 permuted-column homophonic table (cols 7,0,4,3,5,8,9,6,2,1; rows 1x/2x = a-j, 7x/8x = l-u, 0x = v,x,y,z).",
        "# Unmapped singleton word codes in t2 (183 p. 61): 36, 44 (open).",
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
        print(f"key.tsv ok: {len(rows)} entries ({len(att)} attested across t1+t2, {len(rows)-len(att)} grid-inferred; 36 and 44 open).")
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
