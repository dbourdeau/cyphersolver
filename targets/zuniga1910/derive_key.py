"""Build and verify key.tsv for zuniga1910 from the 3x10 homophonic table.

Each Spanish letter sits in one of three rows, with three homophonic tens digits per row
and a fixed units digit (0-9):

  Row 1 (tens 1, 8, 9):  0=a  1=n  2=m  3=h  4=?   5=r  6=x  7=u  8=l  9=z
  Row 2 (tens 2, 3, 5):  0=?  1=?  2=o  3=q  4=y   5=i  6=b  7=g  8=s  9=j
  Row 3 (tens 4, 6, 7):  0=c  1=v  2=?  3=e  4=ll  5=d  6=f  7=t  8=ñ  9=p

23 of the 26 mapped letters (49 distinct codes) are directly attested by the contemporary
pencil glosses on sibling telegrams Folio 4660-4661 (20 Nov 1910) and Folio 5080 p. 1
(25 Nov 1910). That witness-only table (plus its three-tens row partition) decodes 101 of
109 groups (92.7%) of the bare telegram Folio 4786 unchanged. Three additional letters
(66=f, 29/59=j, 99=z; 8 occurrences in Folio 4786, with 29/59 independently confirming
row {2,3,5} col 9) complete the remaining 8 groups. Four unattested cells (14/84/94,
20/30/50, 21/31/51, 42/62/72 — corresponding to ch, k, rr, w in a 30-letter alphabet)
are left unmapped.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent

ROW_TENS = [
    (1, 8, 9),
    (2, 3, 5),
    (4, 6, 7),
]

GRID = [
    {0: "a", 1: "n", 2: "m", 3: "h", 5: "r", 6: "x", 7: "u", 8: "l", 9: "z"},
    {2: "o", 3: "q", 4: "y", 5: "i", 6: "b", 7: "g", 8: "s", 9: "j"},
    {0: "c", 1: "v", 3: "e", 4: "ll", 5: "d", 6: "f", 7: "t", 8: "ñ", 9: "p"},
]


def load_target_tokens():
    txt = (H / "transcription.txt").read_text(encoding="utf-8")
    lines = [l for l in txt.splitlines() if l.strip() and not l.startswith("#") and not l.startswith("@")]
    s = re.sub(r"\{[^}]*\}", " ", " ".join(lines))
    return s.split()


def load_witness_data():
    lines = [l for l in (H / "witnesses.txt").read_text(encoding="utf-8").splitlines() if l.strip() and not l.startswith("#")]
    rows = list(csv.DictReader(lines, delimiter="\t"))
    counts = Counter()
    pairs = []
    for r in rows:
        toks = r["cipher"].split()
        gloss = r["gloss"]
        # Align multi-char ll in gloss
        chars = []
        i = 0
        while i < len(gloss):
            if gloss[i:i+2] == "ll":
                chars.append("ll")
                i += 2
            else:
                chars.append(gloss[i])
                i += 1
        assert len(toks) == len(chars), (r["folio"], r["run"], len(toks), len(chars))
        for t, ch in zip(toks, chars):
            # Exclude the single known clerk slip 17->r in 4660 run 1 (cortaron) from witness key counts
            if r["folio"] == "4660-4661" and r["run"] == "1" and t == "17" and ch == "r":
                pairs.append((r["folio"], t, ch, False))
                continue
            counts[t] += 1
            pairs.append((r["folio"], t, ch, True))
    return counts, pairs


def build_rows():
    t_counts = Counter(load_target_tokens())
    w_counts, w_pairs = load_witness_data()
    w_letters = set()
    for _, t, ch, ok in w_pairs:
        if ok:
            w_letters.add(ch)

    out = []
    for r_idx, (tens, cols) in enumerate(zip(ROW_TENS, GRID)):
        t_str = "/".join(f"{t}x" for t in tens)
        for u, val in sorted(cols.items()):
            for t in tens:
                code = f"{t}{u}"
                wn = w_counts.get(code, 0)
                tn = t_counts.get(code, 0)
                if wn > 0:
                    basis = "witness"
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses (4660-4661/5080), {tn} occ. in 4786"
                elif val in w_letters:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 4786"
                elif tn > 0:
                    basis = "target"
                    note = f"row {t_str} col {u}; {tn} occ. in bare target 4786 (not in witnesses)"
                else:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in 4786, 0 occ. (inferred from {t_str} row)"
                out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Homophonic 3x10 numerical table for zuniga1910 (Porfirio Diaz / Rafael Chousal <-> Col. Ismael G. Zuniga, Nov 1910).",
        "# Row 1 (tens 1,8,9): 0=a 1=n 2=m 3=h 5=r 6=x 7=u 8=l 9=z (col 4 unattested).",
        "# Row 2 (tens 2,3,5): 2=o 3=q 4=y 5=i 6=b 7=g 8=s 9=j (cols 0,1 unattested).",
        "# Row 3 (tens 4,6,7): 0=c 1=v 3=e 4=ll 5=d 6=f 7=t 8=ñ 9=p (col 2 unattested).",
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
        assert w_exact == 181 and w_tot == 182, (w_exact, w_tot)
        t_toks = load_target_tokens()
        w_letters = {ch for _, _, ch, ok in w_pairs if ok}
        t_from_wit = sum(1 for t in t_toks if K.get(t) in w_letters)
        t_direct = sum(1 for t in t_toks if w_counts.get(t, 0) > 0)
        print(
            f"key.tsv ok: {len(rows)} entries (26 letters, 4 cells unmapped); "
            f"witnesses {w_exact}/{w_tot} exact; bare 4786 {t_direct}/{len(t_toks)} direct witness codes, "
            f"{t_from_wit}/{len(t_toks)} ({t_from_wit/len(t_toks):.1%}) witness-only table."
        )
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
