#!/usr/bin/env python3
"""Multi-tier statistical & negative-control validation suite for BnF Espagnol 318 no. 93 (24 Feb 1504).

Verifies:
  1. Official docs/_validate.py on scan-rechecked transcription (validation.tsv, zero polyphony, seeds 1, 2, 3): must PASS.
  2. Official docs/_validate.py on Michael Brackx's preserved Oct 2026 transcription_v3.txt token stream
     (validation_v3_raw.tsv, 1,322 tokens in original order, using RAW_V3_SINGLE_MAP which collapses unsplit v3
     labels 4->e, X->f, f->g, o->o, e->l across 77 positions rather than literal lookup in key_no93.tsv): must PASS.
  3. Zero-code-group spelled-sign-run tests on es-golden-age (order 5, no spaces):
     (a) all 78 code-group types (and open signs) masked out;
     (b) additionally masking gt and gto so even the reclassified sign hypothesis is excluded.
  4. Negative controls:
     - Official docs/_validate.py --control (key refitted onto shuffled ciphertext): must NOT pass.
     - Constant all-'e' and all-'a' degenerate keys: must NOT pass (exits 1 if any negative control passes).
"""
import argparse
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "docs"))

import _validate  # noqa: E402
from lang import lm  # noqa: E402


RAW_V3_SINGLE_MAP = {
    "Z": "-", "%": "-",
    "p": "a", "+": "a", "R": "a",
    "Z2": "b",
    "d": "c",
    "n": "d", "b": "d", "K": "d",
    "A": "e", "gt": "e", "I": "e", "4": "e",
    "X": "f",
    "f": "g",
    "7": "h", "t": "h", "S2": "h",
    "m": "i", "5": "i",
    "E": "l", "e": "l", "P": "l",
    "Y": "m", "H": "m", "Y2": "m",
    "F": "n", "W": "n",
    "O": "o", "o": "o", "Ur": "o", "Os": "o",
    "C": "p",
    "V": "q",
    "M": "r", "Ps": "r", "G": "r",
    "/": "s", "T": "s", "Gb": "s",
    "gto": "t",
    "Q": "u", "Px": "u",
    "U": "y", "y": "y", "U2": "y",
    "Uz": "z", "#": "z",
    "pie": "que", "gnd": "de", "heg": "en", "zoc": "se", "mat": "no", "me": "por",
    "pet": "si", "hif": "es", "hug": "esta", "zoe": "se", "hoe": "el", "gne": "con",
    "luq": "ha", "mae": "la", "nan": "papa", "pif": "qual", "met": "nos",
    "pa": "ue", "gee": "dio", "mez": "medio", "zas": "un", "zer": "uer",
}


def build_raw_v3_pairs() -> Path:
    raw_toks = []
    for line in (HERE / "transcription_v3.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        raw_toks.extend(s.split())
    out = [
        "# model: es-golden-age",
        "# source: transcription_v3.txt (1,322 tokens in Michael Brackx's Oct 2026 order)",
        "# note: single-value projection RAW_V3_SINGLE_MAP (collapsing 4->e, X->f, f->g, o->o, e->l across 77 positions)",
    ]
    for t in raw_toks:
        out.append(f"{t}\t{RAW_V3_SINGLE_MAP.get(t, '?')}")
    dest = HERE / "validation_v3_raw.tsv"
    dest.write_text("\n".join(out) + "\n", encoding="utf-8")
    return dest


def zero_group_sign_run_test(mask_extra: set[str] = frozenset()) -> dict:
    key = {}
    for line in (HERE / "key_no93.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or (line.startswith("#") and "\t" not in line):
            continue
        tok, kind, val, _cnt, status, *_ = line.split("\t")
        key[tok] = (kind, val, status)

    runs = []
    cur = []
    for line in (HERE / "transcription_no93_recheck.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        for t in s.split():
            kind, val, status = key.get(t, ("code", "?", "open"))
            if kind == "null":
                continue
            elif kind == "sign" and status == "firm" and t not in mask_extra:
                cur.append(t)
            else:
                if len(cur) >= 4:
                    runs.append(cur)
                cur = []
    if len(cur) >= 4:
        runs.append(cur)

    es5 = lm.load("es-golden-age", order=5, spaces=False)
    sign_types = sorted({t for r in runs for t in r})
    real_map = {t: key[t][1] for t in sign_types}

    def score_map(m):
        tot_lp = 0.0
        tot_n = 0
        for r in runs:
            txt = lm.norm("".join(m[t] for t in r), "early", spaces=False)
            if len(txt) >= 5:
                arr = es5.encode(txt)
                tot_lp += float(es5.score_idx(arr))
                tot_n += len(txt) - 4
        return tot_lp / max(1, tot_n), tot_n

    real_sc, n_ngrams = score_map(real_map)
    rng = random.Random(15040224)
    vals = [real_map[t] for t in sign_types]
    shuf_scores = []
    for _ in range(200):
        v2 = vals[:]
        rng.shuffle(v2)
        sc, _ = score_map(dict(zip(sign_types, v2)))
        shuf_scores.append(sc)
    mean = sum(shuf_scores) / len(shuf_scores)
    sd = (sum((x - mean) ** 2 for x in shuf_scores) / len(shuf_scores)) ** 0.5
    return {
        "masked_extra": sorted(mask_extra),
        "runs_ge_4_signs": len(runs),
        "order5_windows": n_ngrams,
        "sign_types_in_runs": len(sign_types),
        "real_score_per_window": round(real_sc, 4),
        "perm200_mean": round(mean, 4),
        "perm200_max": round(max(shuf_scores), 4),
        "perm200_sd": round(sd, 4),
        "perm200_z": round((real_sc - mean) / sd, 2),
    }


def constant_key_negative_control(ch: str) -> dict:
    _, toks, vals = _validate.read_pairs(HERE / "validation.tsv")
    tmp = HERE / f"_tmp_const_{ch}.tsv"
    try:
        rows = ["# model: es-golden-age"]
        for t, v in zip(toks, vals):
            if v in ("-", "?"):
                rows.append(f"{t}\t{v}")
            else:
                rows.append(f"{t}\t{ch * len(v)}")
        tmp.write_text("\n".join(rows) + "\n", encoding="utf-8")
        return _validate.validate("esp318no93", pairs=str(tmp), quick=True, seed=1)
    finally:
        if tmp.exists():
            tmp.unlink()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--test-const", choices=["e", "a"], help="Run degenerate constant-key negative control and exit 0 only if it fails")
    args = ap.parse_args()

    if args.test_const:
        r = constant_key_negative_control(args.test_const)
        print(json.dumps(r, indent=2))
        sys.exit(1 if r.get("verdict") == "pass" else 0)

    lines = ["=== BnF Espagnol 318 no. 93 (24 Feb 1504) Validation Report ===", ""]

    r1 = _validate.validate("esp318no93", pairs=str(HERE / "validation.tsv"), quick=False, seed=1)
    r1_s2 = _validate.validate("esp318no93", pairs=str(HERE / "validation.tsv"), quick=False, seed=2)
    r1_s3 = _validate.validate("esp318no93", pairs=str(HERE / "validation.tsv"), quick=False, seed=3)
    lines.append("1. Official docs/_validate.py on transcription_no93_recheck.txt (validation.tsv, seeds 1, 2, 3):")
    lines.append(json.dumps({
        "seed1": r1,
        "seed2_verdict": r1_s2.get("verdict"), "seed2_random_z": r1_s2.get("nulls", {}).get("random keys", {}).get("z"),
        "seed3_verdict": r1_s3.get("verdict"), "seed3_random_z": r1_s3.get("nulls", {}).get("random keys", {}).get("z"),
    }, indent=2))
    lines.append("")

    v3_pairs = build_raw_v3_pairs()
    r2 = _validate.validate("esp318no93", pairs=str(v3_pairs), quick=False, seed=1)
    lines.append("2. Official docs/_validate.py on preserved Oct 2026 transcription_v3.txt (validation_v3_raw.tsv, RAW_V3_SINGLE_MAP):")
    lines.append(json.dumps(r2, indent=2))
    lines.append("")

    r3a = zero_group_sign_run_test()
    r3b = zero_group_sign_run_test({"gt", "gto"})
    lines.append("3. Zero-code-group spelled-sign-run tests (es-golden-age order 5):")
    lines.append(json.dumps({"all_codes_masked": r3a, "codes_plus_gt_gto_masked": r3b}, indent=2))
    lines.append("")

    rc_shuf = _validate.validate("esp318no93", pairs=str(HERE / "validation.tsv"), quick=False, seed=1, control=True)
    rc_e = constant_key_negative_control("e")
    rc_a = constant_key_negative_control("a")
    lines.append("4. Negative controls (must NOT pass):")
    lines.append(f"   - shuffled-ciphertext refit (--control): verdict={rc_shuf.get('verdict')} (z_null2={rc_shuf.get('nulls',{}).get('shuffled refit',{}).get('z')})")
    lines.append(f"   - constant all-'e' key: verdict={rc_e.get('verdict')}")
    lines.append(f"   - constant all-'a' key: verdict={rc_a.get('verdict')}")

    ok = (
        r1.get("verdict") == "pass"
        and r1_s2.get("verdict") == "pass"
        and r1_s3.get("verdict") == "pass"
        and r2.get("verdict") == "pass"
        and r3a["perm200_z"] >= 5.0
        and r3b["perm200_z"] >= 5.0
        and rc_shuf.get("verdict") != "pass"
        and rc_e.get("verdict") != "pass"
        and rc_a.get("verdict") != "pass"
    )
    lines.append("")
    lines.append(f"OVERALL GATE: {'PASS' if ok else 'FAIL'}")
    report = "\n".join(lines) + "\n"
    (HERE / "validation_report.txt").write_text(report, encoding="utf-8")
    print(report)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
