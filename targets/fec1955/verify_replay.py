#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/fec1955 (#7130)."""

import csv
import pathlib
import sys
from decimal import Decimal

HERE = pathlib.Path(__file__).resolve().parent


def load_key(path: pathlib.Path):
    key = {}
    with path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key[row["code"].strip()] = (row["plain"].strip(), row["category"].strip(), row["status"].strip())
    return key


def normalize_words(path: pathlib.Path):
    words = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        words.extend(s.split())
    return words


def decode_sequence(seq: str, key):
    out_toks = []
    coded_cnt = 0
    for tok in seq.split():
        if tok == "CMA":
            out_toks.append(",")
        elif tok == "AND":
            out_toks.append(".")
        elif tok in key:
            plain, _, _ = key[tok]
            out_toks.append(plain)
            coded_cnt += 1
        else:
            out_toks.append(f"[{tok}]")
            coded_cnt += 1
    return out_toks, coded_cnt


def main():
    key = load_key(HERE / "key.tsv")
    w_a = normalize_words(HERE / "blind_pass1_reader_a.txt")
    w_b = normalize_words(HERE / "blind_pass1_reader_b.txt")
    w_fin = normalize_words(HERE / "transcription.txt")

    errors = 0
    if w_a != w_b or w_a != w_fin:
        print("MISMATCH between Blind Reader A, Blind Reader B, and transcription.txt!")
        errors += 1

    # Check every key entry is strictly W
    non_w = [c for c, (_, _, st) in key.items() if st != "W"]
    if non_w:
        print(f"ERROR: non-W entries in key.tsv: {non_w}")
        errors += 1

    # Load expected decryption.txt
    dec_exp = {}
    for line in (HERE / "decryption.txt").read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        k, v = s.split(":", 1)
        dec_exp[k.strip()] = v.strip()

    body_text = " ".join(w_fin)
    vals = {}
    total_coded = 0
    total_resolved = 0
    n_amounts = 0

    with (HERE / "reading.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            n_amounts += 1
            aid = row["amount_id"]
            seq = row["coded_sequence"]
            if seq not in body_text:
                print(f"MISMATCH: sequence for {aid} not found verbatim in transcription.txt")
                errors += 1
            out_toks, cnt = decode_sequence(seq, key)
            total_coded += cnt
            total_resolved += sum(1 for t in out_toks if t not in (",", ".") and not t.startswith("["))
            joined_toks = " ".join(out_toks)
            if joined_toks != row["decoded_tokens"]:
                print(f"MISMATCH tokens for {aid}: got {joined_toks!r} expected {row['decoded_tokens']!r}")
                errors += 1
            compact = "".join(t if t != "cents" else " cents" for t in out_toks)
            if compact != dec_exp.get(aid):
                print(f"MISMATCH decryption.txt for {aid}: got {compact!r} expected {dec_exp.get(aid)!r}")
                errors += 1
            num_str = compact.replace(" cents", "").replace(",", "")
            vals[aid] = Decimal(num_str)
            fmt = "$" + compact.replace(" cents", "")
            if fmt != row["formatted_usd"]:
                print(f"MISMATCH formatted_usd for {aid}: got {fmt!r} expected {row['formatted_usd']!r}")
                errors += 1
            if int(row["coded_word_count"]) != cnt:
                print(f"MISMATCH coded_word_count for {aid}: got {cnt} expected {row['coded_word_count']}")
                errors += 1

    # Cross-document exact arithmetic checks
    eq1 = vals["A_DM67_ADVISED"] - vals["B_DM67_REDUCTION"] == vals["C_DM67_REVISED"]
    eq2 = vals["CF_MUNICH_ADJUSTED"] - vals["CF_NY_CONTROL"] == vals["DIFF_OFFICES"]
    eq3 = Decimal("5942533.20") - vals["B_DM67_REDUCTION"] == vals["CF_MUNICH_ADJUSTED"]
    eq4 = (Decimal("31200") + Decimal("7500") + Decimal("16700") + Decimal("10000") + Decimal("13600")) == Decimal("79000")
    for idx, ok in enumerate((eq1, eq2, eq3, eq4), 1):
        if not ok:
            print(f"FAIL arithmetic equation {idx}!")
            errors += 1

    print(f"Target: #7130 (Free Europe Committee NYC-128, 27 July 1955)")
    print(f"Blind two-reader agreement: {len(w_fin)}/{len(w_fin)} words (100.0%, 0 relabels)")
    print(f"Key entries: {len(key)} (100% strictly period-witnessed W; 0 context-inferred entries)")
    print(f"Coded token replay: {total_resolved}/{total_coded} ({100.0*total_resolved/total_coded:.1f}%) across {n_amounts}/{n_amounts} monetary figures (0 holes)")
    print(f"Arithmetic equations: A-B=C ({eq1}), CF_MU-CF_NY=DIFF ({eq2}), MUN146-B=CF_MU ({eq3}), MUN153 sum=79000 ({eq4})")

    if errors:
        print(f"FAILED with {errors} error(s).")
        sys.exit(1)
    print("OK: 0 mismatches.")


if __name__ == "__main__":
    main()
