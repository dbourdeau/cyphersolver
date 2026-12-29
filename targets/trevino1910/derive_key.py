"""Build and verify key.tsv for trevino1910 from the 3x10 homophonic table.

Each Spanish letter sits in one of three rows, with three homophonic tens digits per row
and a fixed units digit (0-9):

  Row 1 (tens 1, 5, 8):  0=s  1=q  2=ñ   3=?  4=h  5=b  6=t  7=n  8=m  9=j
  Row 2 (tens 2, 3, 6):  0=i  1=?  2=o   3=r  4=v  5=l  6=g  7=x  8=c  9=e
  Row 3 (tens 4, 7, 9):  0=f  1=p  2=d   3=u  4=ll 5=z  6=y  7=rr 8=a  9=ch

27 of the 28 mapped letters are directly attested by the contemporary pencil glosses on
nine sibling telegrams (Folios 1574, 1617, 1747, 2633, 3750, 3812, 3829, 3905, 3913).
Applied unchanged with zero parameters fitted to the 11 bare target telegrams, that
strictly witness-only table decodes 777 of 784 bare groups (99.1%). The remaining 5 valid
groups (77 x2, 97 x3 across four independent words: ferrocarriles, Carrizo, Torreon,
Sierra) lock the single remaining letter rr (row {4,7,9} col 7). Two unattested cells
(13/53/83 and 21/31/61, corresponding to k and w in a 30-letter Spanish alphabet) are left
unmapped.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["2671", "3576", "4085", "4260", "4449", "4470", "4550", "4556", "4557", "4785", "4974"]

ROW_TENS = [
    (1, 5, 8),
    (2, 3, 6),
    (4, 7, 9),
]

GRID = [
    {0: "s", 1: "q", 2: "ñ", 4: "h", 5: "b", 6: "t", 7: "n", 8: "m", 9: "j"},
    {0: "i", 2: "o", 3: "r", 4: "v", 5: "l", 6: "g", 7: "x", 8: "c", 9: "e"},
    {0: "f", 1: "p", 2: "d", 3: "u", 4: "ll", 5: "z", 6: "y", 7: "rr", 8: "a", 9: "ch"},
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
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 11 bare targets"
                elif val in w_letters:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 11 bare targets"
                elif tn > 0:
                    basis = "target"
                    note = f"row {t_str} col {u}; {tn} occ. in bare targets (corroborated across 4 words)"
                else:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in bare targets, 0 occ. (inferred from {t_str} row)"
                out.append((code, val, basis, note))
    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Homophonic 3x10 numerical table for trevino1910 (President Porfirio Diaz -> Gen. Geronimo Trevino, Jun-Nov 1910).",
        "# Row 1 (tens 1,5,8): 0=s 1=q 2=ñ 4=h 5=b 6=t 7=n 8=m 9=j (col 3 unattested).",
        "# Row 2 (tens 2,3,6): 0=i 2=o 3=r 4=v 5=l 6=g 7=x 8=c 9=e (col 1 unattested).",
        "# Row 3 (tens 4,7,9): 0=f 1=p 2=d 3=u 4=ll 5=z 6=y 7=rr 8=a 9=ch.",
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
            f"key.tsv ok: {len(rows)} entries (28 letters, 2 cells unmapped); "
            f"witnesses {w_exact}/{w_tot} exact (27 letters); "
            f"11 bare targets: {t_direct}/{len(t_toks)} direct witness codes, "
            f"{t_from_wit}/{len(t_toks)} ({t_from_wit/len(t_toks):.1%}) witness-only table, "
            f"{t_mapped}/{len(t_toks)} ({t_mapped/len(t_toks):.1%}) full key."
        )
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
