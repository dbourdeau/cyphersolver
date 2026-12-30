#!/usr/bin/env python3
"""Mechanical decoder, count verifier, and null-permutation control for montenegro1828.

Covers all three letters in this folder:
  - CCXVIII.3.208 (15 August 1828, bare): transcription.txt -> decryption.txt (29/30 words)
  - CCXVIII.3.179 (28 July 1828, Principal glossed + Duplicado bare): transcription_3179.txt -> decryption_3179.txt (9/9 words)
  - CCXVIII.2.136 (6 June 1828, glossed null-instruction letter): transcription_2136.txt -> decryption_2136.txt (12/13 words)
"""
import gzip
import json
import math
import random
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

DOCS = [
    (
        "CCXVIII.3.208",
        "transcription.txt",
        "decryption.txt",
        {
            "G01": ["sacar"],
            "G02": ["de", "la"],
            "G03": ["bahia"],
            "G04": ["de", "la"],
            "G05": ["habana"],
            "G06": ["buques"],
            "G07": ["correos"],
            "G08": ["correspondencia"],
            "G09": ["bordo"],
            "G10": ["deje"],
            "G11": ["propiedad"],
            "G12": ["el"],
            "G13": ["corzo"],
            "G14": ["la"],
            "G15": ["marina"],
            "G16": ["republica"],
            "G17": ["el"],
            "G18": ["mando"],
            "G19": ["grado"],
            "G20": ["subalterno"],
            "G21": ["el"],
            "G22": ["y"],
            "G23": ["los"],
            "G24": ["de", "la"],
            "G25": ["carga"],
            "G26": ["a", "bordo"],
        },
        (29, 30, 144),
    ),
    (
        "CCXVIII.3.179",
        "transcription_3179.txt",
        "decryption_3179.txt",
        {
            "G01": ["casos"],
            "G02": ["estraordinarios"],
            "G03": [],  # standalone null pair 180, 193
            "G04": ["principiado"],
            "G05": ["sobre"],
            "G06": ["cuba"],
            "G07": ["la"],
            "G08": ["compra"],
            "G09": ["embarcaciones"],
            "G10": ["oficiales"],
        },
        (9, 9, 79),
    ),
    (
        "CCXVIII.2.136",
        "transcription_2136.txt",
        "decryption_2136.txt",
        {
            "G01": ["en"],
            "G02": ["cifra"],
            "G03": ["sean"],  # 73 93 05 47 -> se[05]n (scribal slip 05 for 35=a)
            "G04": ["mas"],
            "G05": ["dificiles"],
            "G06": ["los"],
            "G07": ["numeros"],
            "G08": ["nada"],
            "G09": ["significan"],
            "G10": ["en", "lo"],
            "G11": ["escrito"],
            "G12": ["interceptarlas"],
        },
        (12, 13, 72),
    ),
]


def load_key():
    mp = {}
    kinds = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        parts = ln.split("\t")
        if len(parts) >= 3 and parts[0].strip():
            c = parts[0].strip()
            mp[c] = parts[1].strip().lower()
            kinds[c] = parts[2].strip()
    return mp, kinds


def parse_transcription(fname):
    rows = []
    for ln in (HERE / fname).read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or "\t" not in s:
            continue
        lbl, body = s.split("\t", 1)
        rows.append((lbl.strip(), body.strip()))
    return rows


def build_decryption(doc_id, rows, mp):
    out = [
        f"# Mechanical decryption of {doc_id} using key.tsv (derived from CCXVIII.3.198 + CCXVIII.2.136).",
        "# Generated strictly by decode.py (nulls drop out; no manual edits).",
    ]
    for lbl, body in rows:
        if lbl == "CLEAR":
            out.append(f"CLEAR: {body}")
        else:
            toks = body.split()
            dec = "".join(mp.get(t, f"[{t}]") for t in toks)
            out.append(f"{lbl}: {dec}")
    return "\n".join(out) + "\n"


def build_validation_tsv(all_doc_rows, mp, kinds):
    out = [
        "# model: es-modern",
        "# source: transcription.txt (CCXVIII.3.208), transcription_3179.txt (CCXVIII.3.179), transcription_2136.txt (CCXVIII.2.136) + key.tsv",
        "# note: 295 number tokens across three letters (277 letter tokens, 17 null tokens, 1 scribal slip 05 in 2.136 left as ?)",
    ]
    for doc_id, rows in all_doc_rows:
        for lbl, body in rows:
            if not lbl.startswith("G"):
                continue
            for t in body.split():
                if kinds.get(t) == "null":
                    val = "-"
                elif t in mp:
                    val = mp[t]
                else:
                    val = "?"
                out.append(f"{t}\t{val}")
    return "\n".join(out) + "\n"


def run_null_control(label, rows, mp, kinds, seed):
    lex_path = HERE.parent.parent / "lang" / "lexicons" / "es.json.gz"
    with gzip.open(lex_path, "rt", encoding="utf-8") as f:
        lex = json.load(f)
    tr = str.maketrans("ÁÉÍÓÚÜÑ", "AEIOUUN")
    counts = {}
    total = 0.0
    for w, freq in lex.items():
        if not isinstance(w, str):
            continue
        s = re.sub(r"[^A-Z]", "", w.upper().translate(tr))
        if len(s) < 4:
            continue
        wt = math.log1p(max(1.0, float(freq) if isinstance(freq, (int, float)) else 1.0))
        for i in range(len(s) - 3):
            g = s[i : i + 4]
            counts[g] = counts.get(g, 0.0) + wt
            total += wt
    floor = math.log(0.01 / max(1.0, total))
    logp = {g: math.log(c / total) for g, c in counts.items()}

    groups = [body.split() for lbl, body in rows if lbl.startswith("G")]
    used_letters = sorted({t for g in groups for t in g if kinds.get(t) == "letter"})
    vals = [mp[t].upper() for t in used_letters]

    def score(cmap):
        s = "".join(cmap.get(t, "") for g in groups for t in g)
        s = re.sub(r"[^A-Z]", "", s.translate(tr))
        tot = sum(logp.get(s[i : i + 4], floor) for i in range(len(s) - 3))
        return tot / (len(s) - 3), len(s) - 3

    real_map = {t: mp[t].upper() for t in used_letters}
    real_sc, nwin = score(real_map)
    rng = random.Random(seed)
    nulls = []
    ge = 0
    for _ in range(5000):
        rng.shuffle(vals)
        sc, _ = score(dict(zip(used_letters, vals)))
        nulls.append(sc)
        if sc >= real_sc:
            ge += 1
    mean = statistics.mean(nulls)
    sd = statistics.stdev(nulls)
    z = (real_sc - mean) / sd
    print(
        f"[{label}] 5,000-trial letter-permutation null ({nwin} 4-gram windows): "
        f"real={real_sc:.4f}, mean={mean:.4f}, sd={sd:.4f}, max={max(nulls):.4f}, "
        f"z={z:.2f}, ge={ge}/5000, p={(ge+1)/5001:.6f}"
    )


def main():
    check = "--check" in sys.argv
    run_ctrl = "--control" in sys.argv
    mp, kinds = load_key()

    all_doc_rows = []
    tot_ok = tot_w = tot_toks = 0
    combined_rows = []

    for doc_id, tfname, dfname, expected, (exp_ok, exp_w, exp_toks) in DOCS:
        rows = parse_transcription(tfname)
        all_doc_rows.append((doc_id, rows))
        combined_rows.extend(rows)

        toks = [t for lbl, body in rows if lbl.startswith("G") for t in body.split()]
        n_nulls = sum(1 for t in toks if kinds.get(t) == "null")
        n_unmapped = sum(1 for t in toks if t not in mp)
        n_letters = len(toks) - n_nulls - n_unmapped

        dec_txt = build_decryption(doc_id, rows, mp)
        dec_path = HERE / dfname
        if check:
            assert dec_path.read_text(encoding="utf-8") == dec_txt, f"{dfname} mismatch"
        else:
            dec_path.write_text(dec_txt, encoding="utf-8")

        w_ok = w_tot = 0
        holes = []
        for lbl, body in rows:
            if lbl not in expected:
                continue
            dec = "".join(mp.get(t, f"[{t}]") for t in body.split())
            exp_words = expected[lbl]
            exp_joined = "".join(exp_words)
            w_tot += len(exp_words)
            if dec == exp_joined:
                w_ok += len(exp_words)
            else:
                assert len(exp_words) == 1
                holes.append(f"{lbl}:{dec}->{exp_words[0]}")

        print(
            f"{doc_id}: {len(toks)} tokens ({n_letters} letters, {n_nulls} nulls, {n_unmapped} unmapped) | "
            f"words {w_ok}/{w_tot} ({100*w_ok/w_tot:.1f}%), holes={len(holes)} ({', '.join(holes) or 'none'})"
        )
        if check:
            assert (w_ok, w_tot, len(toks)) == (exp_ok, exp_w, exp_toks), (
                doc_id, (w_ok, w_tot, len(toks)), (exp_ok, exp_w, exp_toks)
            )
        tot_ok += w_ok
        tot_w += w_tot
        tot_toks += len(toks)

    val_tsv = build_validation_tsv(all_doc_rows, mp, kinds)
    val_path = HERE / "validation.tsv"
    if check:
        assert val_path.read_text(encoding="utf-8") == val_tsv, "validation.tsv mismatch"
    else:
        val_path.write_text(val_tsv, encoding="utf-8")

    print(f"TOTAL (3 documents): {tot_toks} tokens | {tot_ok}/{tot_w} cipher words exact ({100*tot_ok/tot_w:.1f}%), {tot_w - tot_ok} holes.")
    if run_ctrl:
        run_null_control("CCXVIII.3.208 bare", all_doc_rows[0][1], mp, kinds, 202612292)
        run_null_control("All 3 letters combined", combined_rows, mp, kinds, 202612293)
    if check:
        assert (tot_ok, tot_w, tot_toks) == (50, 52, 295)
        print("OK: decode.py --check passed.")


if __name__ == "__main__":
    main()
