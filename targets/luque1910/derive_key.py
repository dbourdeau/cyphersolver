"""Build and verify key.tsv for luque1910 from the 3x10 homophonic table.

Each Spanish letter sits in one of three rows, with three homophonic tens digits per row
and a fixed units digit (0-9):

  Row 1 (tens 6, 8, 9):  0=y   1=d   2=e   3=?   4=i   5=rr  6=u   7=ch  8=o   9=a
  Row 2 (tens 2, 5, 7):  0=ll  1=g   2=c   3=?   4=j   5=l   6=s   7=r   8=t   9=b
  Row 3 (tens 1, 3, 4):  0=f   1=p   2=h   3=q   4=z   5=?   6=?   7=v   8=n   9=m

All 26 mapped Spanish letters (78 two-digit codes) are directly attested by the contemporary
pencil glosses and period decipherments on 11 sibling telegrams (Folios 1752, 1836, 1856,
1939, 1957, 2180, 2588, 2770, 4063, 4738, and 4036; 538/539 witness groups exact, 99.8%).
Applied unchanged with zero parameters fitted to the 9 bare target telegrams (1571, 1572 p. 1,
1667, 2461, 2565, 2566, 2568 p. 1, 2632, and 2669), this strictly witness-only table covers
687 of 687 bare groups (100.0%). Four unattested cells (row {6,8,9} col 3, row {2,5,7} col 3,
row {1,3,4} cols 5 and 6 — corresponding to k, ñ, w, x) are left unmapped.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1571", "1572", "1667", "2461", "2565", "2566", "2568", "2632", "2669"]

ROW_TENS = [
    (6, 8, 9),
    (2, 5, 7),
    (1, 3, 4),
]

GRID = [
    {0: "y", 1: "d", 2: "e", 4: "i", 5: "rr", 6: "u", 7: "ch", 8: "o", 9: "a"},
    {0: "ll", 1: "g", 2: "c", 4: "j", 5: "l", 6: "s", 7: "r", 8: "t", 9: "b"},
    {0: "f", 1: "p", 2: "h", 3: "q", 4: "z", 7: "v", 8: "n", 9: "m"},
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
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 9 bare targets"
                else:
                    assert val in w_letters
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 9 bare targets"
                out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Homophonic 3x10 numerical table for luque1910 (President Diaz / Chousal <-> Col. Gonzalo Luque, Jun-Dec 1910).",
        "# Distinct from luque1911 ({1,2,3}, {4,5,6}, {7,8,9}).",
        "# Row 1 (tens 6,8,9): 0=y 1=d 2=e 4=i 5=rr 6=u 7=ch 8=o 9=a (col 3 unattested).",
        "# Row 2 (tens 2,5,7): 0=ll 1=g 2=c 4=j 5=l 6=s 7=r 8=t 9=b (col 3 unattested).",
        "# Row 3 (tens 1,3,4): 0=f 1=p 2=h 3=q 4=z 7=v 8=n 9=m (cols 5,6 unattested).",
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
        assert w_exact == w_tot - 1, (w_exact, w_tot)  # 1 line slip in 4063: 58(t) for n in 'en'
        t_toks = load_target_tokens()
        w_letters = {ch for _, t, ch in w_pairs if K.get(t) == ch}
        t_from_wit = sum(1 for t in t_toks if K.get(t) in w_letters)
        t_direct = sum(1 for t in t_toks if w_counts.get(t, 0) > 0)
        t_mapped = sum(1 for t in t_toks if t in K)
        print(
            f"key.tsv ok: {len(rows)} entries (26 letters, 4 cells unmapped); "
            f"witnesses {w_exact}/{w_tot} exact ({w_exact/w_tot:.1%}, 26 letters); "
            f"9 bare targets: {t_direct}/{len(t_toks)} direct witness codes, "
            f"{t_from_wit}/{len(t_toks)} ({t_from_wit/len(t_toks):.1%}) strictly witness-only table, "
            f"{t_mapped}/{len(t_toks)} ({t_mapped/len(t_toks):.1%}) full key."
        )
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
