"""Build and verify key.tsv for aznar1910 from the 3x10 homophonic table.

Each Spanish letter sits in one of three rows, with three homophonic tens digits per row
and a fixed units digit (0-9):

  Row 1 (tens 1, 3, 8):  0=v   1=ch  2=t   3=g   4=q   5=n   6=?   7=l   8=e   9=o
  Row 2 (tens 2, 4, 6):  0=r   1=c   2=s   3=?   4=p   5=j   6=?   7=h   8=b   9=m
  Row 3 (tens 5, 7, 9):  0=x   1=a   2=u   3=f   4=z   5=ll  6=y   7=i   8=d   9=ñ

25 of the 27 mapped Spanish letters (75 codes) are directly attested by contemporary pencil
glosses on three sibling telegrams (Folios 1931-1932, 1959, and 2160; 348/349 exact = 99.7%).
Applied unchanged with zero parameters fitted to the two bare outgoing telegrams (Folios 2673
and 3123), this strictly witness-only table covers 88 of 90 bare groups (97.8%). The remaining
2 groups lock two single-occurrence cells in Folio 2673 (25=j in 'dejar' and 75=ll in 'batallón',
confirmed by clear office draft Folio 2646). Three unattested cells ({1,3,8} col 6, {2,4,6}
cols 3 and 6 — corresponding to k, rr, w) are left unmapped.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["2673", "3123"]

ROW_TENS = [
    (1, 3, 8),
    (2, 4, 6),
    (5, 7, 9),
]

GRID = [
    {0: "v", 1: "ch", 2: "t", 3: "g", 4: "q", 5: "n", 7: "l", 8: "e", 9: "o"},
    {0: "r", 1: "c", 2: "s", 4: "p", 5: "j", 7: "h", 8: "b", 9: "m"},
    {0: "x", 1: "a", 2: "u", 3: "f", 4: "z", 5: "ll", 6: "y", 7: "i", 8: "d", 9: "ñ"},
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
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 2 bare targets"
                elif val in w_letters:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 2 bare targets"
                else:
                    basis = "target+draft" if tn > 0 else "row symmetry (target+draft)"
                    note = f"row {t_str} col {u}; fixed by Folio 2673 + clear draft 2646 ({tn} occ. in bare targets)"
                out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Homophonic 3x10 numerical table for aznar1910 (President Porfirio Diaz <-> Gov. Tomas Aznar y Cano, Campeche, Jun-Aug 1910).",
        "# Row 1 (tens 1,3,8): 0=v 1=ch 2=t 3=g 4=q 5=n 7=l 8=e 9=o (col 6 unattested).",
        "# Row 2 (tens 2,4,6): 0=r 1=c 2=s 4=p 5=j 7=h 8=b 9=m (cols 3,6 unattested).",
        "# Row 3 (tens 5,7,9): 0=x 1=a 2=u 3=f 4=z 5=ll 6=y 7=i 8=d 9=ñ (all 10 cols attested).",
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
        assert w_exact == w_tot - 1, (w_exact, w_tot)  # 1 b/v spelling variant in 1931 r4: 28(b) for v in 'verificar'
        t_toks = load_target_tokens()
        w_letters = {ch for _, t, ch in w_pairs if K.get(t) == ch}
        t_from_wit = sum(1 for t in t_toks if K.get(t) in w_letters)
        t_direct = sum(1 for t in t_toks if w_counts.get(t, 0) > 0)
        t_mapped = sum(1 for t in t_toks if t in K)
        print(
            f"key.tsv ok: {len(rows)} entries (27 letters, 3 cells unmapped); "
            f"witnesses {w_exact}/{w_tot} exact ({w_exact/w_tot:.1%}, {len(w_letters)} letters); "
            f"2 bare targets: {t_direct}/{len(t_toks)} direct witness codes, "
            f"{t_from_wit}/{len(t_toks)} ({t_from_wit/len(t_toks):.1%}) strictly witness-only table, "
            f"{t_mapped}/{len(t_toks)} ({t_mapped/len(t_toks):.1%}) full key."
        )
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
