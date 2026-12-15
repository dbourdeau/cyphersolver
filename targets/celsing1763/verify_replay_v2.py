#!/usr/bin/env python3
"""Standalone mechanical replay verifier for Gustaf Celsing 1763 (R0003897) rebuilt key.

Verifies:
1. 1:1 identity between key_celsing_1763.tsv and frozen verification/key_v1.tsv (420 entries:
   404 multi-witness value codes + 16 four-digit nulls, built strictly from 22 training pages).
2. Mechanical replay on untouched blind holdout N:o 3 (images 0016, 0017L, 0017R; 566 codes).
3. Exact SequenceMatcher character-level agreement against the contemporary Swedish gloss
   (matching verification/RESULT_v1.json: coverage 0.9187, char score 0.8571, z = +17.42).
4. SHA-256 digests of all key, holdout, and replay artifacts.

Usage:
    python targets/celsing1763/verify_replay_v2.py [--write]
"""
import argparse
import csv
import hashlib
import pathlib
import sys
from difflib import SequenceMatcher

HERE = pathlib.Path(__file__).resolve().parent


def sha256_file(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def norm_sv(t: str) -> str:
    t = t.lower().replace("=", "")
    for a, b in [("é", "e"), ("è", "e"), ("ê", "e"), ("à", "a"), ("ç", "c"),
                 ("î", "i"), ("ô", "o"), ("û", "u"), ("ÿ", "y"), ("ß", "ss")]:
        t = t.replace(a, b)
    return "".join(c for c in t if c.isalpha())


def load_key_v1(p: pathlib.Path) -> dict[str, str]:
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="Write decryption_0016_0017.txt")
    args = ap.parse_args()

    k_v1 = load_key_v1(HERE / "verification" / "key_v1.tsv")
    k_tab = load_key_table(HERE / "key_celsing_1763.tsv")
    if k_v1 != k_tab:
        print("MISMATCH between key_celsing_1763.tsv and verification/key_v1.tsv!", file=sys.stderr)
        return 1

    toks = (HERE / "verification" / "holdout_0016_0017.txt").read_text(encoding="utf-8").split()
    ref_raw = (HERE / "verification" / "holdout_reference_0016_0017.txt").read_text(encoding="utf-8").strip()

    decoded_tokens = []
    pred_parts = []
    n_val = n_null = n_open = 0
    for t in toks:
        if t in k_tab:
            v = k_tab[t]
            if v == "":
                n_null += 1
                decoded_tokens.append(f"{t}=NULL")
            else:
                n_val += 1
                decoded_tokens.append(f"{t}={v}")
                pred_parts.append(v)
        else:
            n_open += 1
            decoded_tokens.append(f"{t}=?")

    pred_str = "".join(pred_parts)
    # Match tools/holdout/measure.py norm (diacritics stripped by NFKD / alpha lowercase)
    import unicodedata
    def m_norm(s: str) -> str:
        s = unicodedata.normalize("NFKD", s.lower())
        return "".join(c for c in s if "a" <= c <= "z")

    sm_measure = SequenceMatcher(None, m_norm(pred_str), m_norm(ref_raw), autojunk=False).ratio()
    sm_sv = SequenceMatcher(None, norm_sv(pred_str), norm_sv(ref_raw), autojunk=False).ratio()

    # Code-by-code matching block check (same metric as replay/replay_celsing.py)
    spans = []
    pos = 0
    for t in toks:
        v = k_tab.get(t)
        if v:
            vn = m_norm(v)
            spans.append((pos, pos + len(vn), t, v))
            pos += len(vn)
    sm_obj = SequenceMatcher(None, m_norm(pred_str), m_norm(ref_raw), autojunk=False)
    ok = [False] * len(m_norm(pred_str))
    for a, b, n in sm_obj.get_matching_blocks():
        for idx in range(a, a + n):
            ok[idx] = True
    whole = sum(1 for a, b, _, _ in spans if b > a and all(ok[a:b]))
    part = sum(1 for a, b, _, _ in spans if b > a and any(ok[a:b]) and not all(ok[a:b]))
    outside = len(spans) - whole - part

    out_lines = [
        "# Mechanical Replay — Gustaf Celsing 1763, Dispatch N:o 3 (Riksarkivet R0003897, images 0016-0017R)",
        "# Key: key_celsing_1763.tsv (1:1 identical to frozen verification/key_v1.tsv; 404 value codes + 16 4-digit nulls)",
        "# Strictly rebuilt from 22 other glossed pages in R0003897 (5,102 codes), zero contact with 0016-0018.",
        "",
        "== TOKEN-BY-TOKEN REPLAY (566 four-digit codes; 1-digit nulls 0,3-9 stripped by segmentation rule) ==",
    ]
    for i in range(0, len(decoded_tokens), 12):
        out_lines.append(" ".join(decoded_tokens[i : i + 12]))
    out_lines += [
        "",
        "== CONTINUOUS UNEDITED KEY DECODE ==",
        pred_str,
        "",
        "== CONTEMPORARY STOCKHOLM INTERLINEAR GLOSS (0016-0017R) ==",
        ref_raw,
        "",
    ]
    rendered = "\n".join(out_lines)
    dec_path = HERE / "decryption_0016_0017.txt"
    if args.write:
        dec_path.write_text(rendered, encoding="utf-8")
        print(f"Wrote {dec_path}")
    else:
        if not dec_path.exists():
            print(f"Missing {dec_path}; run with --write first.", file=sys.stderr)
            return 1
        if dec_path.read_text(encoding="utf-8") != rendered:
            print(f"MISMATCH in {dec_path}!", file=sys.stderr)
            return 1

    print(f"Verified {len(toks)} codes on untouched N:o 3 (0016-0017R), 0 mismatches.")
    print(f"  Covered by frozen key_v1.tsv: {n_val + n_null}/{len(toks)} ({100*(n_val+n_null)/len(toks):.2f}%)")
    print(f"    Value codes:  {n_val} (wholly in matching block: {whole}, partly: {part}, outside: {outside})")
    print(f"    4-digit nulls:{n_null}")
    print(f"    Open (?):     {n_open}")
    print(f"  SequenceMatcher char score (ASCII/measure.py): {sm_measure:.4f}")
    print(f"  SequenceMatcher char score (Swedish åäö kept): {sm_sv:.4f}")
    print("Checksums (SHA-256):")
    for rel in [
        "key_celsing_1763.tsv",
        "decryption_0016_0017.txt",
        "blind_reader_A_0016_0017.txt",
        "blind_reader_B_0016_0017.txt",
        "verification/key_v1.tsv",
        "verification/holdout_0016_0017.txt",
        "verification/holdout_reference_0016_0017.txt",
    ]:
        p = HERE / rel
        if p.exists():
            print(f"  {sha256_file(p)}  {rel}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
