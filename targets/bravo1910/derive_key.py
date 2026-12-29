"""Build and verify key.tsv for bravo1910 from the 3x10 homophonic table.

Each Spanish letter sits in one of three rows, with three homophonic tens digits per row
and a fixed units digit (0-9):

  Row 1 (tens 1, 2, 3):  0=c   1=a   2=u   3=i   4=l   5=rr  6=o   7=h   8=g   9=e
  Row 2 (tens 4, 5, 6):  0=ll  1=?   2=x   3=r   4=f   5=?   6=q   7=j   8=d   9=p
  Row 3 (tens 7, 8, 9):  0=?   1=ch  2=s   3=z   4=t   5=n   6=y   7=v   8=m   9=b

All 27 mapped Spanish letters (81 two-digit codes) are directly attested by contemporary pencil
glosses on 11 transcribed sibling telegrams (Folios 1576, 1749, 1837, 1857, 1956, 1998, 2140,
2158 [empty UDLAP Contenido], 2239, 2715, and 2771; 573/575 witness groups exact = 99.7%).
Applied unchanged with zero parameters fitted to the three completely bare outgoing telegrams
(Folios 1665, 2331, and 3599), this strictly witness-only table covers 219 of 219 bare groups
(100.0%). Three unattested cells ({4,5,6} cols 1 and 5, {7,8,9} col 0 — k, ñ, w) are unmapped.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1665", "2331", "3599"]

ROW_TENS = [
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9),
]

GRID = [
    {0: "c", 1: "a", 2: "u", 3: "i", 4: "l", 5: "rr", 6: "o", 7: "h", 8: "g", 9: "e"},
    {0: "ll", 2: "x", 3: "r", 4: "f", 6: "q", 7: "j", 8: "d", 9: "p"},
    {1: "ch", 2: "s", 3: "z", 4: "t", 5: "n", 6: "y", 7: "v", 8: "m", 9: "b"},
]


def load_target_tokens():
    toks = []
    for doc in DOCS:
        txt = (H / "transcriptions" / f"{doc}.txt").read_text(encoding="utf-8")
        lines = [l for l in txt.splitlines() if l.strip() and not l.startswith("#")]
        s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
        toks.extend(s.split())
    return toks


def load_witness_data():
    lines = [l for l in (H / "witnesses.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    counts = Counter()
    pairs = []
    for r in rows:
        toks = r["cipher"].split()
        chars = r["gloss"].split()
        assert len(toks) == len(chars), (r["folio"], r["run"], len(toks), len(chars))
        for t, ch in zip(toks, chars):
            counts[t] += 1
            pairs.append((r["folio"], t, ch))
    return counts, pairs


def build_rows():
    t_counts = Counter(load_target_tokens())
    w_counts, w_pairs = load_witness_data()
    K_grid = {}
    for tens, cols in zip(ROW_TENS, GRID):
        for u, val in cols.items():
            for t in tens:
                K_grid[f"{t}{u}"] = val
    w_exact_counts = Counter(t for _, t, ch in w_pairs if K_grid.get(t) == ch)
    w_letters = {ch for _, t, ch in w_pairs if K_grid.get(t) == ch}

    out = []
    for tens, cols in zip(ROW_TENS, GRID):
        t_str = "/".join(f"{t}x" for t in tens)
        for u, val in sorted(cols.items()):
            for t in tens:
                code = f"{t}{u}"
                wn = w_exact_counts.get(code, 0)
                tn = t_counts.get(code, 0)
                if wn > 0:
                    basis = "witness"
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 3 bare targets"
                else:
                    assert val in w_letters, (code, val)
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 3 bare targets"
                out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Homophonic 3x10 numerical table for bravo1910 (President Diaz / Chousal <-> Gen. Ignacio A. Bravo, Yucatan / Quintana Roo, Jun-Sep 1910).",
        "# Row 1 (tens 1,2,3): 0=c 1=a 2=u 3=i 4=l 5=rr 6=o 7=h 8=g 9=e (all 10 cols attested).",
        "# Row 2 (tens 4,5,6): 0=ll 2=x 3=r 4=f 6=q 7=j 8=d 9=p (cols 1,5 unattested).",
        "# Row 3 (tens 7,8,9): 1=ch 2=s 3=z 4=t 5=n 6=y 7=v 8=m 9=b (col 0 unattested).",
        "cipher\tplain\tbasis\tnote",
    ]
    for code, val, basis, note in rows:
        lines.append(f"{code}\t{val}\t{basis}\t{note}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    rows = build_rows()
    tsv = format_tsv(rows)
    if "--check" in sys.argv:
        actual = (H / "key.tsv").read_text(encoding="utf-8")
        assert actual == tsv, "key.tsv differs from derive_key.py output"
        K = {r[0]: r[1] for r in rows}
        w_counts, w_pairs = load_witness_data()
        w_exact = sum(1 for _, t, ch in w_pairs if K.get(t) == ch)
        w_tot = len(w_pairs)
        assert w_exact == w_tot - 2, (w_exact, w_tot)  # 2 slips: 32 for 30 in 2140 'escoltados'; '9' for y in 2158 'hoy'
        t_toks = load_target_tokens()
        w_letters = {ch for _, t, ch in w_pairs if K.get(t) == ch}
        t_from_wit = sum(1 for t in t_toks if K.get(t) in w_letters)
        t_direct = sum(1 for t in t_toks if w_counts.get(t, 0) > 0)
        t_mapped = sum(1 for t in t_toks if t in K)
        print(
            f"key.tsv ok: {len(rows)} entries (27 letters, 3 cells unmapped); "
            f"witnesses {w_exact}/{w_tot} exact ({w_exact/w_tot:.1%}, {len(w_letters)} letters); "
            f"3 bare targets: {t_direct}/{len(t_toks)} direct witness codes, "
            f"{t_from_wit}/{len(t_toks)} ({t_from_wit/len(t_toks):.1%}) strictly witness-only table, "
            f"{t_mapped}/{len(t_toks)} ({t_mapped/len(t_toks):.1%}) full key."
        )
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
