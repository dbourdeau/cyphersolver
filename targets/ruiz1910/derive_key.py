"""Build and verify key.tsv for ruiz1910 from the 3x10 homophonic table.

Each Spanish letter sits in one of three rows, with three homophonic tens digits per row
and a fixed units digit (0-9):

  Row 1 (tens 0, 2, 9):  0=r   1=rr  2=e   3=x   4=v   5=o   6=c   7=l   8=?   9=g
  Row 2 (tens 1, 3, 7):  0=ñ   1=?   2=n   3=s   4=h   5=t   6=m   7=b   8=?   9=j
  Row 3 (tens 5, 6, 8):  0=a   1=ll  2=u   3=y   4=d   5=p   6=i   7=f   8=q   9=z

26 of the 27 mapped Spanish letters (78 codes via 3-tens row symmetry) are directly attested
by contemporary pencil glosses on 7 outgoing sibling telegrams (Folios 1835, 1960, 2178, 2539,
2586, 3747, and 3846; 408/408 witness groups exact = 100.0%). Applied unchanged with zero
parameters fitted to the 8 completely bare outgoing telegrams (Folios 0912, 3231, 3571, 4192,
4451, 4568, 4783, and 4989), this strictly witness-only table covers 370 of 371 bare groups
(99.7%). The sole remaining mapped letter (digraph 61=ll in 'batallón' on Folio 4568) occurs
once in the bare corpus; three unattested grid cells ({0,2,9} col 8, {1,3,7} cols 1 and 8 —
presumably ch, k, w) are left unmapped.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["0912", "3231", "3571", "4192", "4451", "4568", "4783", "4989"]

ROW_TENS = [
    (0, 2, 9),
    (1, 3, 7),
    (5, 6, 8),
]

GRID = [
    {0: "r", 1: "rr", 2: "e", 3: "x", 4: "v", 5: "o", 6: "c", 7: "l", 9: "g"},
    {0: "ñ", 2: "n", 3: "s", 4: "h", 5: "t", 6: "m", 7: "b", 9: "j"},
    {0: "a", 1: "ll", 2: "u", 3: "y", 4: "d", 5: "p", 6: "i", 7: "f", 8: "q", 9: "z"},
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
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 8 bare targets"
                elif val in w_letters:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 8 bare targets"
                elif tn > 0:
                    basis = "target"
                    note = f"row {t_str} col {u}; {tn} occ. in bare target 4568 (batallón; not in witnesses)"
                else:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; digraph attested in bare target 4568, 0 occ. (inferred from {t_str} row)"
                out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Homophonic 3x10 numerical table for ruiz1910 (President Diaz / Chousal -> Gen. Mariano Ruiz, Tepic, Apr-Nov 1910).",
        "# Row 1 (tens 0,2,9): 0=r 1=rr 2=e 3=x 4=v 5=o 6=c 7=l 9=g (col 8 unattested).",
        "# Row 2 (tens 1,3,7): 0=ñ 2=n 3=s 4=h 5=t 6=m 7=b 9=j (cols 1,8 unattested).",
        "# Row 3 (tens 5,6,8): 0=a 1=ll 2=u 3=y 4=d 5=p 6=i 7=f 8=q 9=z (all 10 cols attested; 61=ll from bare 4568).",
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
        assert w_exact == w_tot, (w_exact, w_tot)
        t_toks = load_target_tokens()
        w_letters = {ch for _, t, ch in w_pairs if K.get(t) == ch}
        t_from_wit = sum(1 for t in t_toks if K.get(t) in w_letters)
        t_direct = sum(1 for t in t_toks if w_counts.get(t, 0) > 0)
        t_mapped = sum(1 for t in t_toks if t in K)
        print(
            f"key.tsv ok: {len(rows)} entries (27 letters, 3 cells unmapped); "
            f"witnesses {w_exact}/{w_tot} exact ({w_exact/w_tot:.1%}, {len(w_letters)} letters); "
            f"8 bare targets: {t_direct}/{len(t_toks)} direct witness codes, "
            f"{t_from_wit}/{len(t_toks)} ({t_from_wit/len(t_toks):.1%}) strictly witness-only table, "
            f"{t_mapped}/{len(t_toks)} ({t_mapped/len(t_toks):.1%}) full key."
        )
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
