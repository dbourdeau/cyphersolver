"""Build and verify key.tsv for ahumada1910 (Gov. Col. Miguel Ahumada, Jalisco, 1910).

The cipher is a 00-99 combined homophonic letter grid plus 20-slot syllabic/word nomenclator:
  - Letter rows {0,1,3} (3 homophones/letter): 0=o 1=r 2=f 3=? 4=x 5=y 6=u 7=e 8=a 9=i
  - Letter rows {2,5,6} (3 homophones/letter): 0=q 1=? 2=j 3=b 4=p 5=s 6=z 7=d 8=v 9=c
  - Letter rows {4,8}   (2 homophones/letter): 0=? 1=m 2=? 3=g 4=ch 5=t 6=h 7=l 8=n 9=rr
  - Nomenclator rows 70-79 and 90-99 (17 attested entries):
      70=al, 72=me, 73=ra, 75=do, 76=le, 77=ento, 78=dad, 79=in,
      90=el, 92=de, 93=ma, 94=ar, 95=re, 96=la, 97=cion, 98=ente, 99=con.

24 letters (65 codes via row symmetry) and 15 nomenclator codes (= 80 entries) come exclusively
from 5 contemporary pencil-glossed sibling witnesses (Folios 1578 [empty UDLAP Contenido], 1834,
1996, 2571 [plus typed draft 2547], and 3351; 407/407 witness groups exact = 100.0%). Applied
unchanged with zero parameters fitted to the 8 completely bare outgoing telegrams (Folios 2442
pp. 1-2, 3230 pp. 1-2, 3945, 4127, 4402, 4548, 4646, and 4964), this strictly witness-only table
covers 684 of 690 bare groups (99.1%). The remaining 6 bare groups fix 4 additional values:
72=me (3x across 3 bare telegrams: 2442 'medios', 3945 'metro', 4127 'me'), 49=rr (1x in 2442
'acarrear'), 14=x (1x in 3230 'existe'), and 94=ar (1x in 4127 'hablar').

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["2442", "3230", "3945", "4127", "4402", "4548", "4646", "4964"]

ROW_TENS = [
    (0, 1, 3),
    (2, 5, 6),
    (4, 8),
]

GRID = [
    {0: "o", 1: "r", 2: "f", 4: "x", 5: "y", 6: "u", 7: "e", 8: "a", 9: "i"},
    {0: "q", 2: "j", 3: "b", 4: "p", 5: "s", 6: "z", 7: "d", 8: "v", 9: "c"},
    {1: "m", 3: "g", 4: "ch", 5: "t", 6: "h", 7: "l", 8: "n", 9: "rr"},
]

NOMENCLATOR = {
    "70": "al",
    "72": "me",
    "73": "ra",
    "75": "do",
    "76": "le",
    "77": "ento",
    "78": "dad",
    "79": "in",
    "90": "el",
    "92": "de",
    "93": "ma",
    "94": "ar",
    "95": "re",
    "96": "la",
    "97": "cion",
    "98": "ente",
    "99": "con",
}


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

    K_full = {}
    for tens, cols in zip(ROW_TENS, GRID):
        for u, val in cols.items():
            for t in tens:
                K_full[f"{t}{u}"] = val
    K_full.update(NOMENCLATOR)

    w_exact_counts = Counter(t for _, t, ch in w_pairs if K_full.get(t) == ch)
    w_letters = {ch for _, t, ch in w_pairs if K_full.get(t) == ch and t not in NOMENCLATOR}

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
                    note = f"row {t_str} col {u}; {tn} occ. in bare targets (not in witnesses)"
                else:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in bare targets, 0 occ. (inferred from {t_str} row)"
                out.append((code, val, basis, note))

    for code, val in sorted(NOMENCLATOR.items()):
        wn = w_exact_counts.get(code, 0)
        tn = t_counts.get(code, 0)
        if wn > 0:
            basis = "witness"
            note = f"nomenclator (7x/9x); {wn} occ. in glossed witnesses, {tn} occ. in 8 bare targets"
        else:
            basis = "target"
            note = f"nomenclator (7x/9x); {tn} occ. in bare targets (not in witnesses)"
        out.append((code, val, basis, note))

    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# 00-99 homophonic letter grid + 7x/9x syllabic/word nomenclator for ahumada1910 (Porfirio Diaz <-> Gov. Col. Miguel Ahumada, Jalisco, Jun-Nov 1910).",
        "# Row 1 (tens 0,1,3): 0=o 1=r 2=f 4=x 5=y 6=u 7=e 8=a 9=i (col 3 unattested).",
        "# Row 2 (tens 2,5,6): 0=q 2=j 3=b 4=p 5=s 6=z 7=d 8=v 9=c (col 1 unattested).",
        "# Row 3 (tens 4,8):   1=m 3=g 4=ch 5=t 6=h 7=l 8=n 9=rr (cols 0,2 unattested).",
        "# Nomenclator (tens 7,9): 70=al 72=me 73=ra 75=do 76=le 77=ento 78=dad 79=in 90=el 92=de 93=ma 94=ar 95=re 96=la 97=cion 98=ente 99=con.",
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
        w_exact_codes = {t for _, t, ch in w_pairs if K.get(t) == ch}
        w_letters = {ch for _, t, ch in w_pairs if K.get(t) == ch and t not in NOMENCLATOR}
        wit_allowed = {k for k, v in K.items() if (k in w_exact_codes) or (k not in NOMENCLATOR and v in w_letters)}
        t_from_wit = sum(1 for t in t_toks if t in wit_allowed)
        t_direct = sum(1 for t in t_toks if t in w_exact_codes)
        t_mapped = sum(1 for t in t_toks if t in K)
        print(
            f"key.tsv ok: {len(rows)} entries (26 letters = 70 codes + 17 nomenclator codes; 4 letter cells + 3 nomenclator slots unattested); "
            f"witnesses {w_exact}/{w_tot} exact ({w_exact/w_tot:.1%}, {len(w_letters)} letters + {len(w_exact_codes & set(NOMENCLATOR))} nom); "
            f"8 bare targets: {t_direct}/{len(t_toks)} direct witness codes, "
            f"{t_from_wit}/{len(t_toks)} ({t_from_wit/len(t_toks):.1%}) strictly witness-only table, "
            f"{t_mapped}/{len(t_toks)} ({t_mapped/len(t_toks):.1%}) full key."
        )
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
