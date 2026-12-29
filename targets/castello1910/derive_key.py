"""Build and verify key.tsv for castello1910 from the 3x10 homophonic table.

Each Spanish letter sits in one of three rows, with three homophonic tens digits per row
and a fixed units digit (0-9):

  Row 1 (tens 1, 4, 5):  0=j  1=ñ  2=v  3=o  4=y  5=s  6=m  7=r  8=z  9=l
  Row 2 (tens 2, 3, 9):  0=rr 1=f  2=d  3=u  4=e  5=g  6=x  7=a  8=ch 9=h
  Row 3 (tens 6, 7, 8):  0=n  1=?  2=?  3=t  4=?  5=b  6=c  7=i  8=p  9=q

24 of the 27 mapped letters are directly attested by the contemporary pencil glosses on
four sibling telegrams (Folios 1878, 2819 p. 1, 3699, and 4906; 322/322 exact). Applied
unchanged with zero parameters fitted to the 4 bare target telegrams (3120, 4447, 4462,
5151), that strictly witness-only table decodes 380 of 384 bare groups (99.0%). The
remaining 4 groups lock three rare letters: ch (28/38 across two homophones in aprovecho
and mucha, confirming row {2,3,9} col 8), x (26 in exigencias), and z (48 in vez). Three
unattested cells in row {6,7,8} (cols 1, 2, 4 — corresponding to k, ll, w) are left
unmapped.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["3120", "4447", "4462", "5151"]

ROW_TENS = [
    (1, 4, 5),
    (2, 3, 9),
    (6, 7, 8),
]

GRID = [
    {0: "j", 1: "ñ", 2: "v", 3: "o", 4: "y", 5: "s", 6: "m", 7: "r", 8: "z", 9: "l"},
    {0: "rr", 1: "f", 2: "d", 3: "u", 4: "e", 5: "g", 6: "x", 7: "a", 8: "ch", 9: "h"},
    {0: "n", 3: "t", 5: "b", 6: "c", 7: "i", 8: "p", 9: "q"},
]


def load_target_tokens():
    toks = []
    for doc in DOCS:
        txt = (H / "transcriptions" / f"{doc}.txt").read_text(encoding="utf-8")
        lines = [l for l in txt.splitlines() if l.strip() and not l.startswith("#")]
        s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
        toks.extend(s.split())
    return toks


def split_spanish_units(gloss):
    chars = []
    for word in gloss.split():
        i = 0
        while i < len(word):
            if word[i:i+2] in ("ch", "ll", "rr"):
                chars.append(word[i:i+2])
                i += 2
            else:
                chars.append(word[i])
                i += 1
    return chars


def load_witness_data():
    lines = [l for l in (H / "witnesses.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    counts = Counter()
    pairs = []
    for r in rows:
        toks = r["cipher"].split()
        chars = split_spanish_units(r["gloss"])
        assert len(toks) == len(chars), (r["folio"], r["run"], len(toks), len(chars))
        for t, ch in zip(toks, chars):
            counts[t] += 1
            pairs.append((r["folio"], t, ch, True))
    return counts, pairs


def build_rows():
    t_counts = Counter(load_target_tokens())
    w_counts, w_pairs = load_witness_data()
    w_letters = {ch for _, _, ch, ok in w_pairs if ok}

    out = []
    for tens, cols in zip(ROW_TENS, GRID):
        t_str = "/".join(f"{t}x" for t in tens)
        for u, val in sorted(cols.items()):
            for t in tens:
                code = f"{t}{u}"
                wn = w_counts.get(code, 0)
                tn = t_counts.get(code, 0)
                if wn > 0:
                    basis = "witness"
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 4 bare targets"
                elif val in w_letters:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 4 bare targets"
                elif tn > 0:
                    basis = "target"
                    note = f"row {t_str} col {u}; {tn} occ. in bare targets (not in witnesses)"
                else:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in bare targets, 0 occ. (inferred from {t_str} row)"
                out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Homophonic 3x10 numerical table for castello1910 (President Diaz / Chousal <-> Gov. Juan B. Castello, Jun-Nov 1910).",
        "# Row 1 (tens 1,4,5): 0=j 1=ñ 2=v 3=o 4=y 5=s 6=m 7=r 8=z 9=l.",
        "# Row 2 (tens 2,3,9): 0=rr 1=f 2=d 3=u 4=e 5=g 6=x 7=a 8=ch 9=h.",
        "# Row 3 (tens 6,7,8): 0=n 3=t 5=b 6=c 7=i 8=p 9=q (cols 1,2,4 unattested).",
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
        w_exact = sum(1 for _, t, ch, _ in w_pairs if K.get(t) == ch)
        w_tot = len(w_pairs)
        assert w_exact == w_tot, (w_exact, w_tot)
        t_toks = load_target_tokens()
        w_letters = {ch for _, _, ch, ok in w_pairs if ok}
        t_from_wit = sum(1 for t in t_toks if K.get(t) in w_letters)
        t_direct = sum(1 for t in t_toks if w_counts.get(t, 0) > 0)
        t_mapped = sum(1 for t in t_toks if t in K)
        print(
            f"key.tsv ok: {len(rows)} entries (27 letters, 3 cells unmapped); "
            f"witnesses {w_exact}/{w_tot} exact (24 letters); "
            f"4 bare targets: {t_direct}/{len(t_toks)} direct witness codes, "
            f"{t_from_wit}/{len(t_toks)} ({t_from_wit/len(t_toks):.1%}) witness-only table, "
            f"{t_mapped}/{len(t_toks)} ({t_mapped/len(t_toks):.1%}) full key."
        )
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
