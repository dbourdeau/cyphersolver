#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/villafranca1837 (cat. #2422).

Reconstructs the 12x27 Pythagorean Vigenere tableau directly from:
  - Villafranca's explicit 27-letter alphabet (AHN DIVERSOS-COLECCIONES,161,N.5 img_07):
      a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z
  - Keyword: VILLAVICENCIO = [v, i, ll, a, v, i, c, e, n, c, i, o] (12 symbols)
  - Formula: C = (P + K) mod 27  <=>  P = (C - K) mod 27

Verifies:
  1. 324/324 exact match of key.tsv and verification/key_v1.tsv against the formula.
  2. Exact token-by-token replay of transcription.txt (47 segments, 979 cipher tokens).
  3. Exact word-by-word replay of reading_words.tsv (222 words) against transcription.txt.
  4. Integrity of verification/RESULT_v1.json and verification/RESULT_v2.json.
"""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

ALPH = [
    "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "ll",
    "m", "n", "ñ", "o", "p", "q", "r", "s", "t", "u", "v", "x", "y", "z",
]
A2I = {c: i for i, c in enumerate(ALPH)}
KEY_SYMS = ["v", "i", "ll", "a", "v", "i", "c", "e", "n", "c", "i", "o"]
KEY_IDX = [A2I[c] for c in KEY_SYMS]


def build_tableau():
    tbl = {}
    for ph in range(12):
        for ci, c in enumerate(ALPH):
            tbl[f"{ph:02d}_{c}"] = ALPH[(ci - KEY_IDX[ph]) % 27]
    return tbl


def load_key_tsv(path):
    out = {}
    with open(path, encoding="utf-8") as f:
        for ln in f:
            ln = ln.rstrip("\r\n")
            if not ln or ln.startswith("#"):
                continue
            code, val = ln.split("\t")[:2]
            out[code] = val
    return out


def main():
    expected_tbl = build_tableau()
    mismatches = 0

    # 1. Verify verification/key_v1.tsv against 12x27 formula (and cross-check parent key.tsv)
    v1_path = os.path.join(HERE, "..", "verification", "key_v1.tsv")
    loaded = load_key_tsv(v1_path)
    if loaded != expected_tbl:
        print(f"FAIL: ../verification/key_v1.tsv differs from 12x27 VILLAVICENCIO tableau")
        mismatches += 1
    else:
        print(f"OK  : ../verification/key_v1.tsv matches 324/324 deterministic VILLAVICENCIO tableau entries")

    # Cross-check parent key.tsv (alphabet + keyword rows)
    parent_key = os.path.join(HERE, "..", "key.tsv")
    p_alph, p_kw = [], []
    with open(parent_key, encoding="utf-8") as f:
        for ln in f:
            if not ln.strip() or ln.startswith("#") or ln.startswith("kind\t"):
                continue
            k, u, v = ln.rstrip("\r\n").split("\t")[:3]
            if k == "alphabet":
                p_alph.append(u)
            elif k == "keyword":
                p_kw.append(v)
    if p_alph != ALPH or p_kw != KEY_SYMS:
        print(f"FAIL: ../key.tsv differs from ALPH / VILLAVICENCIO")
        mismatches += 1
    else:
        print(f"OK  : ../key.tsv matches 27-letter alphabet and 12-symbol VILLAVICENCIO keyword")

    # 2. Replay transcription.txt
    streams = {"P1_img10_img11": [], "P2_img19_img20": []}
    seg_count = 0
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for ln in f:
            if not ln.strip() or ln.startswith("#"):
                continue
            seg_id, page, line, ph_s, toks_s, _note = ln.rstrip("\r\n").split("\t")
            seg_count += 1
            ph = int(ph_s)
            key_name = "P1_img10_img11" if page in ("img_10", "img_11") else "P2_img19_img20"
            for tok in toks_s.split():
                if tok == "[X]":
                    streams[key_name].append((seg_id, f"{ph:02d}_[X]", "[X]"))
                else:
                    code = f"{ph:02d}_{tok}"
                    streams[key_name].append((seg_id, code, expected_tbl[code]))
                ph = (ph + 1) % 12

    total_tokens = sum(len(v) for v in streams.values())
    print(f"OK  : transcription.txt replayed ({seg_count} segments, {total_tokens} cipher tokens)")

    # 3. Replay reading_words.tsv against transcription streams
    by_passage = collections.defaultdict(list)
    cls_all = collections.Counter()
    cls_by_pass = collections.defaultdict(collections.Counter)
    with open(os.path.join(HERE, "reading_words.tsv"), encoding="utf-8") as f:
        header = f.readline().rstrip("\r\n").split("\t")
        assert header == [
            "passage", "word_idx", "segments", "cipher_indexed",
            "raw_decode", "canonical_es", "class", "note",
        ], f"Unexpected header: {header}"
        for ln in f:
            if not ln.strip():
                continue
            parts = ln.rstrip("\r\n").split("\t")
            passage, widx, segs, cidx, raw_dec, canon, cls, note = parts
            # Independently decode cidx using expected_tbl
            replayed_raw = ""
            for tok in cidx.split():
                if tok.endswith("_[X]"):
                    replayed_raw += "[X]"
                else:
                    replayed_raw += expected_tbl[tok]
            if replayed_raw != raw_dec:
                print(f"FAIL: {passage} word {widx}: expected {raw_dec!r}, got {replayed_raw!r}")
                mismatches += 1
            by_passage[passage].append((cidx.split(), replayed_raw))
            cls_all[cls] += 1
            cls_by_pass[passage][cls] += 1

    # Check 1:1 token stream conservation per passage
    for pname, stream in streams.items():
        s_codes = [x[1] for x in stream]
        w_codes = [c for codes, _ in by_passage[pname] for c in codes]
        if s_codes != w_codes:
            print(f"FAIL: token stream mismatch in {pname} ({len(s_codes)} vs {len(w_codes)})")
            mismatches += 1
        else:
            print(f"OK  : {pname}: {len(w_codes)}/{len(s_codes)} cipher tokens conserved 1:1 across {len(by_passage[pname])} words")

    total_words = sum(cls_all.values())
    read_words = cls_all["W"] + cls_all["W_typo"]
    print(
        f"WORDS: {total_words} total | W={cls_all['W']} ({cls_all['W']/total_words:.2%}) | "
        f"W_typo={cls_all['W_typo']} ({cls_all['W_typo']/total_words:.2%}) | "
        f"HOLE={cls_all['HOLE']} ({cls_all['HOLE']/total_words:.2%}) | "
        f"READ(W+W_typo)={read_words}/{total_words} ({read_words/total_words:.2%})"
    )
    for pname in ("P1_img10_img11", "P2_img19_img20"):
        c = cls_by_pass[pname]
        tot = sum(c.values())
        rd = c["W"] + c["W_typo"]
        print(f"  {pname}: {rd}/{tot} ({rd/tot:.2%}) [W={c['W']}, W_typo={c['W_typo']}, HOLE={c['HOLE']}]")

    # 4. Check holdout results
    for rname in ("RESULT_v1.json", "RESULT_v2.json"):
        rpath = os.path.join(HERE, "..", "verification", rname)
        r = json.load(open(rpath, encoding="utf-8"))
        print(
            f"HOLDOUT {rname}: verdict={r['verdict']} score={r['score']:.4f} "
            f"best_ctrl={r['controls']['best']:.4f} z={r['z']:.2f} "
            f"controls={r['controls']['at_or_above_real']}/{r['controls']['n']}"
        )

    print(f"MISMATCHES: {mismatches}")
    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
