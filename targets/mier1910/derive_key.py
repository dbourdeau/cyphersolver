"""Build and verify key.tsv for mier1910 (Gov. Gen. José María Mier, Nuevo León, 1910).

The cipher is a pure scrambled 3x10 homophonic two-digit letter table (tens digit 0 unused):
  - Row 1 (tens {1,2,3}): 0=x 1=? 2=r 3=g 4=ch 5=z 6=p 7=c 8=ñ 9=y
  - Row 2 (tens {4,5,6}): 0=v 1=w 2=q 3=d 4=n  5=b 6=m 7=a 8=i 9=?
  - Row 3 (tens {7,8,9}): 0=j 1=t 2=s 3=l 4=e  5=? 6=h 7=f 8=u 9=o

25 of the 27 mapped Spanish letters (75 of 81 codes via 3-way row symmetry) come strictly from
8 contemporary pencil-glossed outgoing sibling witnesses (Folios 1513, 1618 [clear draft 1598],
2018, 2143, 3799, 3811, 3884, and 4018; 566/567 witness groups exact = 99.8%, 1 slip 99=o for
98=u in 3799 'que'). Applied unchanged to the 5 completely bare outgoing telegrams (403 total
cipher groups), this strictly witness-only table covers 400 of 403 bare groups (99.3%; 391
direct witness code forms + 9 via row symmetry). The remaining 3 bare groups fix the 2 rare
letters x ({10,20,30}: 10 in 1669 'exagerada' and 4653 'anexos') and w ({41,51,61}: 41 in 4491
'Washington'). Three cells ({1,2,3} col 1, {4,5,6} col 9, {7,8,9} col 5, presumably k, ll, rr)
are unattested.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1669", "2567", "4491", "4518", "4653"]

ROW_TENS = [
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9),
]

GRID = [
    {0: "x", 2: "r", 3: "g", 4: "ch", 5: "z", 6: "p", 7: "c", 8: "ñ", 9: "y"},
    {0: "v", 1: "w", 2: "q", 3: "d", 4: "n", 5: "b", 6: "m", 7: "a", 8: "i"},
    {0: "j", 1: "t", 2: "s", 3: "l", 4: "e", 6: "h", 7: "f", 8: "u", 9: "o"},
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
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 5 bare targets"
                elif val in w_letters:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 5 bare targets"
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
        "# Pure 3x10 homophonic two-digit letter table for mier1910 (Porfirio Diaz -> Gov. Gen. Jose Maria Mier, Monterrey, Nuevo Leon, Jun-Nov 1910).",
        "# Row 1 (tens 1,2,3): 0=x 2=r 3=g 4=ch 5=z 6=p 7=c 8=ñ 9=y (col 1 unattested).",
        "# Row 2 (tens 4,5,6): 0=v 1=w 2=q 3=d 4=n 5=b 6=m 7=a 8=i (col 9 unattested).",
        "# Row 3 (tens 7,8,9): 0=j 1=t 2=s 3=l 4=e 6=h 7=f 8=u 9=o (col 5 unattested).",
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
        print(f"    strictly witness-only coverage on 5 bare targets: {t_wit_all}/{len(t_toks)} ({100*t_wit_all/len(t_toks):.1f}%; {t_wit_direct} direct + {t_wit_all-t_wit_direct} row symmetry)")
        print(f"    full-key coverage on 5 bare targets: {t_all}/{len(t_toks)} ({100*t_all/len(t_toks):.1f}%)")
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print(f"Wrote key.tsv ({len(rows)} entries)")
