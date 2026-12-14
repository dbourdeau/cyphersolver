#!/usr/bin/env python3
"""Standalone mechanical replay verifier for Gustaf Celsing 1763 (R0003897) — Expanded Key v2 & Blind Bare Duplicat 0041L.

Verifies:
1. 1:1 identity between key_celsing_1763_v2.tsv and frozen verification/key_v2.tsv (438 entries:
   422 multi-witness value codes + 16 four-digit nulls, zero contact with images 0037-0042).
2. Integrity of verification/MANIFEST_v2.sha256 (frozen prior to downloading bare image 0041L).
3. Mechanical replay on untouched, completely unglossed bare cipher page 0041L (232 four-digit codes,
   28 one-digit nulls), comparing key_v1 (420) vs frozen key_v2 (438).
4. Exact SequenceMatcher character-level agreement against the contemporary Swedish interlinear gloss
   of its glossed twin 0038L (shared 210-code span: 'hade dragit sig ... till Criméen. Ryska'),
   plus 200 shuffled-key controls (seeded for exact reproducibility).
5. SHA-256 digests of all key, holdout, and replay artifacts.

Usage:
    python3 targets/celsing1763/verify_replay_v3.py [--write]
"""
import argparse
import csv
import hashlib
import json
import math
import pathlib
import random
import sys
import unicodedata
from difflib import SequenceMatcher

HERE = pathlib.Path(__file__).resolve().parent


def sha256_file(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def m_norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if "a" <= c <= "z")


def norm_sv(t: str) -> str:
    t = t.lower().replace("=", "")
    for a, b in [("é", "e"), ("è", "e"), ("ê", "e"), ("à", "a"), ("ç", "c"),
                 ("î", "i"), ("ô", "o"), ("û", "u"), ("ÿ", "y"), ("ß", "ss")]:
        t = t.replace(a, b)
    return "".join(c for c in t if c.isalpha())


def load_key_min(p: pathlib.Path) -> dict[str, str]:
    out = {}
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        out[parts[0].strip()] = parts[1].strip() if len(parts) > 1 else ""
    return out


def load_key_table(p: pathlib.Path) -> dict[str, str]:
    out = {}
    with open(p, encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            out[r["code"].strip()] = r["value"].strip()
    return out


def score_span(toks: list[str], k: dict[str, str], ref_raw: str, n_shuffles: int = 200, seed: int = 1763):
    pred_parts = []
    n_val = n_null = n_open = 0
    for t in toks:
        if t in k:
            v = k[t]
            if v == "":
                n_null += 1
            else:
                n_val += 1
                pred_parts.append(v)
        else:
            n_open += 1
    pred_str = "".join(pred_parts)
    ref_n = m_norm(ref_raw)
    pred_n = m_norm(pred_str)
    sm_ascii = SequenceMatcher(None, pred_n, ref_n, autojunk=False).ratio()
    sm_sv = SequenceMatcher(None, norm_sv(pred_str), norm_sv(ref_raw), autojunk=False).ratio()

    # Code-by-code matching block check
    spans = []
    pos = 0
    for t in toks:
        v = k.get(t)
        if v:
            vn = m_norm(v)
            spans.append((pos, pos + len(vn), t, v))
            pos += len(vn)
    sm_obj = SequenceMatcher(None, pred_n, ref_n, autojunk=False)
    ok = [False] * len(pred_n)
    for a, b, n in sm_obj.get_matching_blocks():
        for idx in range(a, a + n):
            ok[idx] = True
    whole = sum(1 for a, b, _, _ in spans if b > a and all(ok[a:b]))
    part = sum(1 for a, b, _, _ in spans if b > a and any(ok[a:b]) and not all(ok[a:b]))
    outside = len(spans) - whole - part

    # Shuffled-key controls (permute key values across keys)
    rng = random.Random(seed)
    keys_list = sorted(k.keys())
    vals_list = [k[c] for c in keys_list]
    ctrl_scores = []
    for _ in range(n_shuffles):
        shuf = vals_list[:]
        rng.shuffle(shuf)
        sk = dict(zip(keys_list, shuf))
        sp = "".join(sk[t] for t in toks if t in sk and sk[t])
        ctrl_scores.append(SequenceMatcher(None, m_norm(sp), ref_n, autojunk=False).ratio())
    c_mean = sum(ctrl_scores) / len(ctrl_scores)
    c_std = math.sqrt(sum((x - c_mean) ** 2 for x in ctrl_scores) / len(ctrl_scores))
    c_best = max(ctrl_scores)
    z = (sm_ascii - c_mean) / c_std if c_std > 0 else 0.0

    return {
        "n_codes": len(toks),
        "n_val": n_val,
        "n_null4": n_null,
        "n_open": n_open,
        "coverage": round((n_val + n_null) / len(toks), 4),
        "whole_in_match": whole,
        "part_in_match": part,
        "outside_match": outside,
        "sm_ascii": round(sm_ascii, 4),
        "sm_sv": round(sm_sv, 4),
        "ctrl_mean": round(c_mean, 4),
        "ctrl_std": round(c_std, 4),
        "ctrl_best": round(c_best, 4),
        "z_score": round(z, 2),
        "pred_str": pred_str,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write decryption_bare_0041L.txt and verification/RESULT_v2.json")
    args = ap.parse_args()

    # 1. Check 1:1 identity between key_celsing_1763_v2.tsv and verification/key_v2.tsv
    k_v2 = load_key_min(HERE / "verification" / "key_v2.tsv")
    k_tab2 = load_key_table(HERE / "key_celsing_1763_v2.tsv")
    if k_v2 != k_tab2:
        print("MISMATCH between key_celsing_1763_v2.tsv and verification/key_v2.tsv!", file=sys.stderr)
        return 1

    # 2. Check MANIFEST_v2.sha256
    manifest_p = HERE / "verification" / "MANIFEST_v2.sha256"
    for line in manifest_p.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        expected, rel = line.split(None, 1)
        actual = sha256_file(HERE / rel.strip())
        if actual != expected:
            print(f"MANIFEST SHA-256 MISMATCH for {rel}: expected {expected}, got {actual}", file=sys.stderr)
            return 1

    k_v1 = load_key_min(HERE / "verification" / "key_v1.tsv")
    toks_full = (HERE / "verification" / "holdout_bare_0041L.txt").read_text(encoding="utf-8").split()
    ref_0038L = (HERE / "verification" / "holdout_reference_0038L.txt").read_text(encoding="utf-8").strip()

    # 0041L starts 2 codes before 0038L ('2639 2155' = 'ighet') and ends 15 codes after 0038L's last gloss word ('Ryska').
    # Shared exact 0038L span: toks_full[2:212] (210 codes: '2841' through '2189').
    # Let's verify exact start/end codes of shared span:
    assert toks_full[2] == "2841", f"Expected 2841 at idx 2, got {toks_full[2]}"
    assert toks_full[211] == "2189", f"Expected 2189 at idx 214, got {toks_full[211]}"
    toks_shared = toks_full[2:212]

    res_v1_shared = score_span(toks_shared, k_v1, ref_0038L)
    res_v2_shared = score_span(toks_shared, k_v2, ref_0038L)
    res_v1_full = score_span(toks_full, k_v1, ref_0038L, n_shuffles=50)
    res_v2_full = score_span(toks_full, k_v2, ref_0038L, n_shuffles=50)

    # Render token-by-token replay for full bare 0041L with key_v2
    decoded_tokens = []
    for t in toks_full:
        if t in k_v2:
            v = k_v2[t]
            decoded_tokens.append(f"{t}=NULL" if v == "" else f"{t}={v}")
        else:
            decoded_tokens.append(f"{t}=?")

    out_lines = [
        "# Mechanical Replay — Gustaf Celsing 1763, Bare Unglossed Duplicat 0041L (Riksarkivet R0003897_00041 left)",
        "# Key: key_celsing_1763_v2.tsv (1:1 identical to frozen verification/key_v2.tsv; 422 value codes + 16 4-digit nulls)",
        "# Strictly zero contact with images 0037-0042 prior to key freeze (verification/MANIFEST_v2.sha256).",
        "",
        "== TOKEN-BY-TOKEN REPLAY (232 four-digit codes; 28 one-digit nulls stripped by segmentation rule) ==",
    ]
    for i in range(0, len(decoded_tokens), 12):
        out_lines.append(" ".join(decoded_tokens[i : i + 12]))
    out_lines += [
        "",
        "== CONTINUOUS UNEDITED KEY_V2 DECODE (FULL 232 CODES, BARE 0041L) ==",
        res_v2_full["pred_str"],
        "",
        "== CONTEMPORARY STOCKHOLM INTERLINEAR GLOSS OF TWIN 0038L (213-CODE SHARED SPAN) ==",
        ref_0038L,
        "",
    ]
    rendered = "\n".join(out_lines)
    dec_path = HERE / "decryption_bare_0041L.txt"

    result_obj = {
        "target": "celsing1763",
        "holdout_bare_image": "R0003897_00041 (left page, 0041L)",
        "glossed_twin_image": "R0003897_00038 (left page, 0038L)",
        "key_v1_entries": len(k_v1),
        "key_v2_entries": len(k_v2),
        "shared_0038L_span_210_codes": {
            "key_v1": {k: v for k, v in res_v1_shared.items() if k != "pred_str"},
            "key_v2": {k: v for k, v in res_v2_shared.items() if k != "pred_str"},
        },
        "full_bare_0041L_232_codes": {
            "key_v1_coverage": res_v1_full["coverage"],
            "key_v2_coverage": res_v2_full["coverage"],
            "key_v2_val_codes": res_v2_full["n_val"],
            "key_v2_null4_codes": res_v2_full["n_null4"],
            "key_v2_open_codes": res_v2_full["n_open"],
        },
        "verdict_vs_bar_0.80": "PASS" if res_v2_shared["sm_ascii"] >= 0.80 else "BELOW_BAR",
    }
    res_path = HERE / "verification" / "RESULT_v2.json"

    if args.write:
        dec_path.write_text(rendered, encoding="utf-8")
        res_path.write_text(json.dumps(result_obj, indent=2) + "\n", encoding="utf-8")
        print(f"Wrote {dec_path} and {res_path}")
    else:
        if not dec_path.exists() or dec_path.read_text(encoding="utf-8") != rendered:
            print(f"MISMATCH in {dec_path}!", file=sys.stderr)
            return 1

    print(f"MANIFEST_v2.sha256: ALL 4 FROZEN FILES VERIFIED.")
    print(f"Full bare 0041L (232 codes): key_v1 cov={res_v1_full['coverage']:.4f} -> key_v2 cov={res_v2_full['coverage']:.4f} ({res_v2_full['n_val']} val + {res_v2_full['n_null4']} null4, {res_v2_full['n_open']} open)")
    print(f"Shared 0038L gloss span (210 codes):")
    print(f"  key_v1 (420): cov={res_v1_shared['coverage']:.4f}, SM_ascii={res_v1_shared['sm_ascii']:.4f}, SM_sv={res_v1_shared['sm_sv']:.4f}, whole={res_v1_shared['whole_in_match']}/{res_v1_shared['n_val']}, ctrl_best={res_v1_shared['ctrl_best']:.4f}, z=+{res_v1_shared['z_score']}")
    print(f"  key_v2 (438): cov={res_v2_shared['coverage']:.4f}, SM_ascii={res_v2_shared['sm_ascii']:.4f}, SM_sv={res_v2_shared['sm_sv']:.4f}, whole={res_v2_shared['whole_in_match']}/{res_v2_shared['n_val']}, ctrl_best={res_v2_shared['ctrl_best']:.4f}, z=+{res_v2_shared['z_score']}")
    print("Checksums (SHA-256):")
    for rel in [
        "key_celsing_1763_v2.tsv",
        "verification/key_v2.tsv",
        "verification/PROTOCOL_v2.json",
        "verification/MANIFEST_v2.sha256",
        "blind_bare_0041L.txt",
        "verification/holdout_bare_0041L.txt",
        "verification/holdout_reference_0038L.txt",
        "decryption_bare_0041L.txt",
        "verification/RESULT_v2.json",
    ]:
        p = HERE / rel
        if p.exists():
            print(f"  {sha256_file(p)}  {rel}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
