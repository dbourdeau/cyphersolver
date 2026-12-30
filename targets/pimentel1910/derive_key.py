"""Build and verify key.tsv for pimentel1910 (Gov. Lic. Emilio Pimentel, Oaxaca, 1910).

The cipher is a pure scrambled 3x10 homophonic two-digit letter table (tens digit 0 unused):
  - Row 1 (tens {1,3,4}): 0=t 1=rr 2=? 3=a 4=u 5=d 6=b 7=g 8=z 9=n
  - Row 2 (tens {2,5,6}): 0=s 1=x  2=h 3=o 4=m 5=l 6=c 7=j 8=v 9=p
  - Row 3 (tens {7,8,9}): 0=? 1=i  2=q 3=r 4=f 5=ñ 6=e 7=ll 8=ch 9=y

ALL 28 mapped Spanish letters (84 codes via 3-way row symmetry; only 2 cells unattested, presumably
k and w) come 100.0% EXCLUSIVELY from 6 contemporary pencil-glossed outgoing sibling witnesses
(Folios 1751, 2041, 2260, 3350, 3429, and 3748 pp. 1-2; 598/598 witness groups exact = 100.0%).
Zero parameters are fitted to any bare target. Applied unchanged to the 6 completely bare outgoing
telegrams (Folios 1664 p. 1, 1668 p. 1, 2537, 3232, 4973, and 5091), this strictly witness-only
table covers 474 of 474 bare groups (100.0%; 471/474 = 99.4% direct witness code forms + 3/474 via
row symmetry: 11=rr in 1668 'correo' and 75=ñ 2x in 1664 'Chilapeños').

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1664", "1668", "2537", "3232", "4973", "5091"]

ROW_TENS = [
    (1, 3, 4),
    (2, 5, 6),
    (7, 8, 9),
]

GRID = [
    {0: "t", 1: "rr", 3: "a", 4: "u", 5: "d", 6: "b", 7: "g", 8: "z", 9: "n"},
    {0: "s", 1: "x", 2: "h", 3: "o", 4: "m", 5: "l", 6: "c", 7: "j", 8: "v", 9: "p"},
    {1: "i", 2: "q", 3: "r", 4: "f", 5: "ñ", 6: "e", 7: "ll", 8: "ch", 9: "y"},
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
    _, w_pairs = load_witness_data()

    K_full = {}
    for tens, cols in zip(ROW_TENS, GRID):
        for u, val in cols.items():
            for t in tens:
                K_full[f"{t}{u}"] = val

    w_exact_counts = Counter(t for _, t, ch in w_pairs if K_full.get(t) == ch)
    w_letters = {ch for _, t, ch in w_pairs if K_full.get(t) == ch}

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
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 6 bare targets"
                else:
                    assert val in w_letters, (code, val)
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 6 bare targets"
                out.append((code, val, basis, note))

    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Pure 3x10 homophonic two-digit letter table for pimentel1910 (Porfirio Diaz -> Gov. Lic. Emilio Pimentel, Oaxaca, Jun-Nov 1910).",
        "# Row 1 (tens 1,3,4): 0=t 1=rr 3=a 4=u 5=d 6=b 7=g 8=z 9=n (col 2 unattested).",
        "# Row 2 (tens 2,5,6): 0=s 1=x 2=h 3=o 4=m 5=l 6=c 7=j 8=v 9=p.",
        "# Row 3 (tens 7,8,9): 1=i 2=q 3=r 4=f 5=ñ 6=e 7=ll 8=ch 9=y (col 0 unattested).",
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
        _, w_pairs = load_witness_data()
        w_match = sum(1 for _, t, ch in w_pairs if K.get(t) == ch)
        w_exact_codes = {t for _, t, ch in w_pairs if K.get(t) == ch}
        t_toks = load_target_tokens()
        t_wit_direct = sum(1 for t in t_toks if t in w_exact_codes)
        t_wit_all = sum(1 for t in t_toks if t in K)
        print(f"OK: key.tsv ({len(rows)} entries = {len(set(K.values()))} letters, 100% witness-derived)")
        print(f"    witnesses: {w_match}/{len(w_pairs)} exact ({100*w_match/len(w_pairs):.1f}%, {len(w_exact_codes)} exact codes)")
        print(f"    strictly witness-only coverage on 6 bare targets: {t_wit_all}/{len(t_toks)} ({100*t_wit_all/len(t_toks):.1f}%; {t_wit_direct} direct + {t_wit_all-t_wit_direct} row symmetry)")
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print(f"Wrote key.tsv ({len(rows)} entries)")
