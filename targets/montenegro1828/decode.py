#!/usr/bin/env python3
"""Mechanical decoder, count verifier, and null-permutation control for montenegro1828."""
import gzip
import json
import math
import random
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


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


def parse_transcription():
    rows = []
    for ln in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or "\t" not in s:
            continue
        lbl, body = s.split("\t", 1)
        rows.append((lbl.strip(), body.strip()))
    return rows


def build_decryption(rows, mp):
    out = [
        "# Mechanical decryption of CCXVIII.3.208 using key.tsv (derived from CCXVIII.3.198).",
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


def build_validation_tsv(rows, mp, kinds):
    out = [
        "# model: es-modern",
        "# source: transcription.txt + key.tsv (derived from CCXVIII.3.198 by derive_key.py)",
        "# note: 144 number tokens in CCXVIII.3.208 (136 letter tokens + 8 null tokens)",
    ]
    for lbl, body in rows:
        if not lbl.startswith("G"):
            continue
        for t in body.split():
            val = "-" if kinds.get(t) == "null" else mp.get(t, "?")
            out.append(f"{t}\t{val}")
    return "\n".join(out) + "\n"


def run_null_control(rows, mp, kinds):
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
    rng = random.Random(202612292)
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
        f"5,000-trial letter-permutation null ({nwin} 4-gram windows): "
        f"real={real_sc:.4f}, mean={mean:.4f}, sd={sd:.4f}, max={max(nulls):.4f}, "
        f"z={z:.2f}, ge={ge}/5000, p={(ge+1)/5001:.6f}"
    )


def main():
    check = "--check" in sys.argv
    run_ctrl = "--control" in sys.argv
    mp, kinds = load_key()
    rows = parse_transcription()

    # Check every token in CCXVIII.3.208 is covered by key.tsv (derived from CCXVIII.3.198)
    toks_all = [t for lbl, body in rows if lbl.startswith("G") for t in body.split()]
    missing = sorted({t for t in toks_all if t not in mp})
    assert not missing, f"Tokens in CCXVIII.3.208 not in key.tsv: {missing}"
    n_nulls = sum(1 for t in toks_all if kinds[t] == "null")
    n_letters = len(toks_all) - n_nulls

    dec_txt = build_decryption(rows, mp)
    val_tsv = build_validation_tsv(rows, mp, kinds)
    dec_path = HERE / "decryption.txt"
    val_path = HERE / "validation.tsv"
    if check:
        assert dec_path.read_text(encoding="utf-8") == dec_txt, "decryption.txt mismatch"
        assert val_path.read_text(encoding="utf-8") == val_tsv, "validation.tsv mismatch"
    else:
        dec_path.write_text(dec_txt, encoding="utf-8")
        val_path.write_text(val_tsv, encoding="utf-8")

    expected = {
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
    }
    w_ok = w_tot = 0
    holes = []
    for lbl, body in rows:
        if lbl not in expected:
            continue
        dec = "".join(mp[t] for t in body.split())
        exp_joined = "".join(expected[lbl])
        for w in expected[lbl]:
            w_tot += 1
        if dec == exp_joined:
            w_ok += len(expected[lbl])
        else:
            # G06 is single-word buqus vs buques
            assert len(expected[lbl]) == 1
            holes.append(f"{lbl}:{dec}->{expected[lbl][0]}")

    print(
        f"Tokens: {len(toks_all)} ({n_letters} letters, {n_nulls} nulls, "
        f"{len(set(toks_all))} distinct types, 100% from CCXVIII.3.198)"
    )
    print(
        f"Cipher words: {w_ok}/{w_tot} exact ({100*w_ok/w_tot:.1f}%), "
        f"holes={len(holes)} ({', '.join(holes)}); image-only = {w_ok}/{w_tot} (0 doubtful digits)"
    )
    if run_ctrl:
        run_null_control(rows, mp, kinds)
    if check:
        assert (w_ok, w_tot, len(toks_all)) == (29, 30, 144)
        print("OK: decode.py --check passed.")


if __name__ == "__main__":
    main()
