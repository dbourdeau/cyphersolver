"""Build and verify key.tsv for martinez1910 ('Clave Sr. Gobernador', Puebla, 1910).

The cipher is a 00-99 combined homophonic letter grid plus 20-slot syllabic/word nomenclator:
  - Letter rows {0,1,3} (3 homophones/letter): 0=ch 1=a 2=j 3=r 4=b 5=? 6=rr 7=c 8=l 9=s
  - Letter rows {2,4,5} (3 homophones/letter): 0=ñ  1=ll 2=t 3=d 4=m 5=u 6=e 7=n 8=v 9=f
  - Letter rows {6,8}   (2 homophones/letter): 0=z  1=?  2=g 3=o 4=x 5=h 6=p 7=y 8=i 9=q
  - Nomenclator rows 70-79 and 90-99 (16 attested entries):
      70=ud, 71=juez, 72=qui, 73=es, 74=para, 75=ente, 77=con, 78=ento,
      90=me, 91=de, 93=las, 94=por, 95=que, 96=cion, 98=ria, 99=distrito.

24 letters and 11 nomenclator codes come exclusively from 4 contemporary pencil-glossed
sibling telegrams (Folios 1615, 2538, 3998, 5075; 249/252 groups exact, 98.8%). Applied
unchanged with zero parameters fitted to the 6 bare target telegrams (2502, 3645, 4649,
4970, 5146 pp. 1-2, 5148), this strictly witness-only table covers 679 of 703 bare groups
(96.6%). The remaining 24 groups lock 4 additional letters (65/85=h 9x across both homophones,
89=q 5x, 80=z 2x, 50=ñ 1x) and 5 additional nomenclator codes (72=qui 3x, 90=me 2x, 70=ud 1x,
74=para 1x, 98=ria 1x).

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["2502", "3645", "4649", "4970", "5146", "5148"]

ROW_TENS = [
    (0, 1, 3),
    (2, 4, 5),
    (6, 8),
]

GRID = [
    {0: "ch", 1: "a", 2: "j", 3: "r", 4: "b", 6: "rr", 7: "c", 8: "l", 9: "s"},
    {0: "ñ", 1: "ll", 2: "t", 3: "d", 4: "m", 5: "u", 6: "e", 7: "n", 8: "v", 9: "f"},
    {0: "z", 2: "g", 3: "o", 4: "x", 5: "h", 6: "p", 7: "y", 8: "i", 9: "q"},
]

NOMENCLATOR = {
    "70": "ud",
    "71": "juez",
    "72": "qui",
    "73": "es",
    "74": "para",
    "75": "ente",
    "77": "con",
    "78": "ento",
    "90": "me",
    "91": "de",
    "93": "las",
    "94": "por",
    "95": "que",
    "96": "cion",
    "98": "ria",
    "99": "distrito",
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
                    note = f"row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 6 bare targets"
                elif val in w_letters:
                    basis = "row symmetry"
                    note = f"row {t_str} col {u}; letter attested in witnesses, {tn} occ. in 6 bare targets"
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
            note = f"nomenclator (7x/9x); {wn} occ. in glossed witnesses, {tn} occ. in 6 bare targets"
        else:
            basis = "target"
            note = f"nomenclator (7x/9x); {tn} occ. in bare targets (not in witnesses)"
        out.append((code, val, basis, note))

    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# 00-99 homophonic letter grid + 7x/9x syllabic/word nomenclator for martinez1910 ('Clave Sr. Gobernador', Puebla, 1910).",
        "# Row 1 (tens 0,1,3): 0=ch 1=a 2=j 3=r 4=b 6=rr 7=c 8=l 9=s (col 5 unattested).",
        "# Row 2 (tens 2,4,5): 0=ñ 1=ll 2=t 3=d 4=m 5=u 6=e 7=n 8=v 9=f.",
        "# Row 3 (tens 6,8):   0=z 2=g 3=o 4=x 5=h 6=p 7=y 8=i 9=q (col 1 unattested).",
        "# Nomenclator (tens 7,9): 70=ud 71=juez 72=qui 73=es 74=para 75=ente 77=con 78=ento 90=me 91=de 93=las 94=por 95=que 96=cion 98=ria 99=distrito.",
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
        assert w_exact == w_tot - 3, (w_exact, w_tot)  # 3 line slips in incoming witness 5075
        t_toks = load_target_tokens()
        w_exact_codes = {t for _, t, ch in w_pairs if K.get(t) == ch}
        w_letters = {ch for _, t, ch in w_pairs if K.get(t) == ch and t not in NOMENCLATOR}
        wit_allowed = {k for k, v in K.items() if (k in w_exact_codes) or (k not in NOMENCLATOR and v in w_letters)}
        t_from_wit = sum(1 for t in t_toks if t in wit_allowed)
        t_direct = sum(1 for t in t_toks if t in w_exact_codes)
        t_mapped = sum(1 for t in t_toks if t in K)
        print(
            f"key.tsv ok: {len(rows)} entries (28 letters = 75 codes + 16 nomenclator codes; 2 letter cells + 4 nomenclator slots unattested); "
            f"witnesses {w_exact}/{w_tot} exact ({w_exact/w_tot:.1%}); "
            f"6 bare targets: {t_direct}/{len(t_toks)} direct witness codes, "
            f"{t_from_wit}/{len(t_toks)} ({t_from_wit/len(t_toks):.1%}) strictly witness-only table, "
            f"{t_mapped}/{len(t_toks)} ({t_mapped/len(t_toks):.1%}) full key."
        )
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print("Wrote key.tsv")
