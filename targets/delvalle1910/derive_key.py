"""Build and verify key.tsv for delvalle1910 (Gov. Lic. Jesús del Valle, Coahuila, 1910).

The cipher is a pure scrambled 3x10 homophonic two-digit letter table (tens digit 0 unused):
  - Row 1 (tens {2,7,9}): 0=q 1=ll 2=c 3=u 4=z 5=p 6=g 7=t 8=a 9=l
  - Row 2 (tens {3,6,8}): 0=j 1=ñ  2=n 3=e 4=d 5=rr 6=b 7=? 8=y 9=o
  - Row 3 (tens {1,4,5}): 0=f 1=s  2=m 3=h 4=ch 5=v 6=i 7=x 8=r 9=?

26 of the 28 mapped Spanish letters (78 of 84 codes via 3-way row symmetry) come strictly from
5 contemporary pencil-glossed outgoing sibling witnesses (Folios 2848 block 1, 3813 pp. 1-2,
3943, 3999, and 4643; 461/462 witness groups exact = 99.8%, 1 slip 53=h for d in 3943).
Applied unchanged to the 11 completely bare outgoing telegrams (726 total cipher groups, incl.
1 margin-clipped token '7?' in 4191), this strictly witness-only table covers 720 of 726 bare
groups (99.2%; 710 direct witness code forms + 10 via row symmetry). The remaining 5 intact bare
groups fix the 2 rare letters ll ({21,71,91}: 21 in 1670 'llenar', 91 in 4084 'Boquillas' and
4782 'llegan') and x ({17,47,57}: 17 twice in 4084 'Texas'). Two cells ({3,6,8} col 7 and
{1,4,5} col 9, presumably k and w) are unattested.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1670", "1855", "2821", "3574", "3575", "4084", "4191", "4517", "4552", "4555", "4782"]

ROW_TENS = [
    (2, 7, 9),
    (3, 6, 8),
    (1, 4, 5),
]

GRID = [
    {0: "q", 1: "ll", 2: "c", 3: "u", 4: "z", 5: "p", 6: "g", 7: "t", 8: "a", 9: "l"},
    {0: "j", 1: "ñ", 2: "n", 3: "e", 4: "d", 5: "rr", 6: "b", 8: "y", 9: "o"},
    {0: "f", 1: "s", 2: "m", 3: "h", 4: "ch", 5: "v", 6: "i", 7: "x", 8: "r"},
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
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 11 bare targets"
                elif val in w_letters:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 11 bare targets"
                elif tn > 0:
                    basis = "bare target"
                    note = f"row {t_str} col {u}; rare letter fixed in bare targets ({tn} occ.)"
                else:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; row completion of rare bare-target letter '{val}'"
                out.append((code, val, basis, note))

    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Pure 3x10 homophonic two-digit letter table for delvalle1910 (Porfirio Diaz -> Gov. Lic. Jesus del Valle, Saltillo, Coahuila, Jun-Nov 1910).",
        "# Row 1 (tens 2,7,9): 0=q 1=ll 2=c 3=u 4=z 5=p 6=g 7=t 8=a 9=l.",
        "# Row 2 (tens 3,6,8): 0=j 1=ñ 2=n 3=e 4=d 5=rr 6=b 8=y 9=o (col 7 unattested).",
        "# Row 3 (tens 1,4,5): 0=f 1=s 2=m 3=h 4=ch 5=v 6=i 7=x 8=r (col 9 unattested).",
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
        w_letters = {ch for _, t, ch in w_pairs if K.get(t) == ch}
        K_wit_only = {k: v for k, v in K.items() if v in w_letters}
        t_toks = load_target_tokens()
        t_wit_direct = sum(1 for t in t_toks if t in w_exact_codes)
        t_wit_all = sum(1 for t in t_toks if t in K_wit_only)
        t_all = sum(1 for t in t_toks if t in K)
        print(f"OK: key.tsv ({len(rows)} entries = {len(set(K.values()))} letters; {len(w_letters)} letters / {len(K_wit_only)} codes strictly witness-derived)")
        print(f"    witnesses: {w_match}/{len(w_pairs)} exact ({100*w_match/len(w_pairs):.1f}%, {len(w_exact_codes)} exact codes)")
        print(f"    strictly witness-only coverage on 11 bare targets: {t_wit_all}/{len(t_toks)} ({100*t_wit_all/len(t_toks):.1f}%; {t_wit_direct} direct + {t_wit_all-t_wit_direct} row symmetry)")
        print(f"    full-key coverage on 11 bare targets: {t_all}/{len(t_toks)} ({100*t_all/len(t_toks):.1f}%, 1 margin-clipped token '7?' in 4191)")
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print(f"Wrote key.tsv ({len(rows)} entries)")
