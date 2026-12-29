"""Build and verify key.tsv for dehesa1910 (Gov. Teodoro A. Dehesa, Veracruz, 1910).

The cipher is a combined 11-98 homophonic letter grid plus syllabic/word nomenclator:
  - 3-homophone block {1,2,3}: 1=u 2=a 3=que 4=r 5=e 6=de 7=i 8=o (+ singleton 39=ud)
  - 2-homophone block {4,6}:   2=d 4=ll 5=f 7=g 8=h (+ tens-6 singletons 60=por, 61=j, 63=general)
  - 2-homophone block {7,8}:   2=s 4=b 5=c 7=l 8=t (+ tens-7 singletons 70=con, 73=ente, 76=dad, 79=las)
  - Tens-5 block: 50=para, 51=p, 53=cion, 54=q, 55=m, 57=n, 58=ñ, 59=es
  - Tens-9 block: 90=qui, 92=v, 93=ria, 94=ch, 95=y, 96=os, 97=rr, 98=z

63 of the 68 mapped codes (all 49 letter codes covering 26 Spanish letters + 14 nomenclator codes,
including 13=que via {13,23,33} row symmetry and 63=general from the contemporary clarification in
Folio 4246) come exclusively from 8 contemporary pencil-glossed outgoing sibling witnesses (Folios
1614, 2820 p. 1, 2875-2876, 3144, 3432, 3798, 3987, and 4246; 744/745 witness groups exact = 99.9%).
Applied unchanged with zero parameters fitted to the 10 completely bare outgoing telegrams, this
strictly witness-only table covers 508 of 517 bare groups (98.3%; 506 direct witness codes + 2 row
symmetry). The remaining 9 bare group occurrences fix 5 nomenclator codes: 79=las (4x across 3 bare
telegrams: 1573, 3121, 3227 [2x]), 39=ud (1573), 76=dad (3227, plus 1 clerk slip 76 for 74 in 3121),
70=con (3646), and 93=ria (3996).

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   verify key.tsv and witness/target coverage
"""
import csv, pathlib, re, sys
from collections import Counter

H = pathlib.Path(__file__).resolve().parent
DOCS = ["1573", "3121", "3227", "3259", "3570", "3646", "3996", "4514", "4558", "4988"]

ROW_BLOCKS = [
    ((1, 2, 3), {1: "u", 2: "a", 3: "que", 4: "r", 5: "e", 6: "de", 7: "i", 8: "o"}),
    ((4, 6), {2: "d", 4: "ll", 5: "f", 7: "g", 8: "h"}),
    ((7, 8), {2: "s", 4: "b", 5: "c", 7: "l", 8: "t"}),
]

SINGLETONS = {
    "39": ("ud", "nomenclator"),
    "50": ("para", "nomenclator"),
    "51": ("p", "letter (tens 5)"),
    "53": ("cion", "nomenclator"),
    "54": ("q", "letter (tens 5)"),
    "55": ("m", "letter (tens 5)"),
    "57": ("n", "letter (tens 5)"),
    "58": ("ñ", "letter (tens 5)"),
    "59": ("es", "nomenclator"),
    "60": ("por", "nomenclator"),
    "61": ("j", "letter (tens 6)"),
    "63": ("general", "nomenclator"),
    "70": ("con", "nomenclator"),
    "73": ("ente", "nomenclator"),
    "76": ("dad", "nomenclator"),
    "79": ("las", "nomenclator"),
    "90": ("qui", "nomenclator"),
    "92": ("v", "letter (tens 9)"),
    "93": ("ria", "nomenclator"),
    "94": ("ch", "letter (tens 9)"),
    "95": ("y", "letter (tens 9)"),
    "96": ("os", "nomenclator"),
    "97": ("rr", "letter (tens 9)"),
    "98": ("z", "letter (tens 9)"),
}

NOMENCLATOR_CODES = {
    "13", "23", "33", "16", "26", "36", "39",
    "50", "53", "59", "60", "63", "70", "73", "76", "79", "90", "93", "96",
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
    _, w_pairs = load_witness_data()

    K_full = {}
    for tens, cols in ROW_BLOCKS:
        for u, val in cols.items():
            for t in tens:
                K_full[f"{t}{u}"] = val
    for code, (val, _) in SINGLETONS.items():
        K_full[code] = val

    w_exact_counts = Counter(t for _, t, ch in w_pairs if K_full.get(t) == ch)
    w_vals = {ch for _, t, ch in w_pairs if K_full.get(t) == ch}

    out = []
    for tens, cols in ROW_BLOCKS:
        t_str = "/".join(f"{t}x" for t in tens)
        for u, val in sorted(cols.items()):
            for t in tens:
                code = f"{t}{u}"
                wn = w_exact_counts.get(code, 0)
                tn = t_counts.get(code, 0)
                kind = "nomenclator" if code in NOMENCLATOR_CODES else "letter"
                if wn > 0:
                    basis = "witness"
                    note = f"{kind} row {t_str} col {u}; {wn} occ. in glossed witnesses, {tn} occ. in 10 bare targets"
                elif val in w_vals:
                    basis = "row symmetry"
                    note = f"{kind} row {t_str} col {u}; value attested in witnesses, {tn} occ. in 10 bare targets"
                else:
                    basis = "target"
                    note = f"{kind} row {t_str} col {u}; {tn} occ. in 10 bare targets"
                out.append((code, val, basis, note))

    for code, (val, kind) in sorted(SINGLETONS.items()):
        wn = w_exact_counts.get(code, 0)
        tn = t_counts.get(code, 0)
        if wn > 0:
            basis = "witness"
            note = f"{kind}; {wn} occ. in glossed witnesses, {tn} occ. in 10 bare targets"
        else:
            basis = "target"
            note = f"{kind}; {tn} occ. in 10 bare targets (not in witnesses)"
        out.append((code, val, basis, note))

    out.sort(key=lambda x: int(x[0]))
    return out


def format_tsv(rows):
    lines = [
        "# Combined 11-98 homophonic letter grid + syllabic/word nomenclator for dehesa1910 (Porfirio Diaz -> Gov. Teodoro A. Dehesa, Veracruz, Jun-Nov 1910).",
        "# 3-homophone block {1,2,3}: 1=u 2=a 3=que 4=r 5=e 6=de 7=i 8=o (+ 39=ud).",
        "# 2-homophone block {4,6}: 2=d 4=ll 5=f 7=g 8=h (+ 60=por, 61=j, 63=general).",
        "# 2-homophone block {7,8}: 2=s 4=b 5=c 7=l 8=t (+ 70=con, 73=ente, 76=dad, 79=las).",
        "# Tens-5 singletons: 50=para 51=p 53=cion 54=q 55=m 57=n 58=ñ 59=es. Tens-9 singletons: 90=qui 92=v 93=ria 94=ch 95=y 96=os 97=rr 98=z.",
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
        wit_allowed = {r[0] for r in rows if r[2] in ("witness", "row symmetry")}
        t_toks = load_target_tokens()
        t_wit_direct = sum(1 for t in t_toks if t in w_exact_codes)
        t_wit_sym = sum(1 for t in t_toks if t in wit_allowed)
        print(f"OK: key.tsv ({len(rows)} entries: {len(rows)-len(NOMENCLATOR_CODES)} letter + {len(NOMENCLATOR_CODES)} nomenclator)")
        print(f"    witnesses: {w_match}/{len(w_pairs)} exact ({100*w_match/len(w_pairs):.1f}%, {len(w_exact_codes)} exact codes)")
        print(f"    strictly witness-only coverage on 10 bare targets: {t_wit_sym}/{len(t_toks)} ({100*t_wit_sym/len(t_toks):.1f}%; {t_wit_direct} direct + {t_wit_sym-t_wit_direct} row symmetry)")
    else:
        (H / "key.tsv").write_text(tsv, encoding="utf-8")
        print(f"Wrote key.tsv ({len(rows)} entries)")
