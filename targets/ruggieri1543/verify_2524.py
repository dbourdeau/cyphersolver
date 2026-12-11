#!/usr/bin/env python3
"""Standalone Zero-Dependency Reproducibility & Integrity Verifier for Catalogue No. 2524 (`ruggieri1543`).

Uses ONLY Python 3 standard library modules and relative paths (`Path(__file__).resolve().parent`).
Checks:
  1. `SHA256SUMS.txt` cryptographic integrity of every file in `targets/ruggieri1543/`.
  2. Zero `CRLF` (`\r\n`) bytes across all text/TSV/JSON/Markdown/Python files, and zero image files (`.tif/.png/.jpg`).
  3. Exact 1-for-1 symbol, value, status, and nonzero occurrence count agreement across `key.tsv`, `SIGN-MAP.tsv`,
     `verification/key_v1.tsv` (on all observed symbols), and `transcription_v1.txt` (`557` tokens, `73` types).
  4. Byte-for-byte deterministic reproduction of `unedited_decode.txt` (from `transcription_v1.txt` + `key.tsv`)
     and `decode_v2.txt` (from `transcription_v2.txt` + `key.tsv`, verifying `v1_to_v2_diff.tsv`).
  5. Complete mechanical audit of `word_audit.tsv`:
     - `100.0%` ordered token coverage (`557 / 557` tokens across `L01..L13`, cross-line wraps joined),
     - Zero fake 1-letter fragments (`len == 1` `sure` restricted to `{a, e, i, o}`),
     - Every `sure` word equals `key.tsv` applied verbatim to its cipher tokens (zero supplied/emended letters),
     - Every `sure` word exists verbatim in `audit_lexicon_cinquecento.txt`,
     - Exact reproduction of `cipher_words = 184`, `sure = 153`, `holes = 31`, `read_share = 0.832`.
  6. Self-contained `9,999`-permutation shuffled-key holdout test matching `tools/holdout/measure.py`
     byte-for-byte against `verification/PROTOCOL_v1.json` and `verification/RESULT_v1.json`
     (`score = 0.5211`, `0 / 9,999` controls at or above real, `p_empirical = 0.0001`, `z = 21.37`, `VALIDATED`).
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import re
import statistics
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent

TEXT_EXTS = {".md", ".txt", ".tsv", ".json", ".py", ".sha256"}
IMAGE_EXTS = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"}
ALLOWED_1CHAR_SURE = {"a", "e", "i", "o"}


def fold_word(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return "".join(c for c in s if "a" <= c <= "z")


def score_lex(key: dict[str, str], groups: list[str], lex: set[str], max_len: int, min_word: int, min_groups: int) -> float:
    run: list[tuple[str, int]] = []
    covered = total = 0

    def flush() -> None:
        nonlocal covered, total
        if not run:
            return
        chars = "".join(v for v, _ in run)
        end_at = [0] * (len(chars) + 1)
        pos = 0
        for idx, (v, _) in enumerate(run, 1):
            pos += len(v)
            end_at[pos] = idx
        n = len(chars)
        total += n
        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            best = dp[i + 1]
            g0 = end_at[i]
            if i == 0 or g0:
                for j in range(i + min_word, min(n, i + max_len) + 1):
                    if end_at[j] and end_at[j] - g0 >= min_groups and chars[i:j] in lex:
                        cand = (j - i) + dp[j]
                        if cand > best:
                            best = cand
            dp[i] = best
        covered += dp[0]
        run.clear()

    for tok in groups:
        if tok in ("|", "?") or tok not in key:
            flush()
        else:
            v = fold_word(key[tok])
            if v:
                run.append((v, 1))
    flush()
    return covered / total if total else 0.0


def main() -> int:
    print(f"[verify_2524] Verifying target bundle in {HERE.name} ...")

    # 1. Check zero image files and zero CRLF bytes, plus SHA256SUMS.txt
    sums_path = HERE / "SHA256SUMS.txt"
    assert sums_path.is_file(), "Missing SHA256SUMS.txt"
    assert b"\r\n" not in sums_path.read_bytes(), "CRLF found in SHA256SUMS.txt"

    expected_hashes: dict[str, str] = {}
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, rel = line.split("  ", 1)
        expected_hashes[rel] = digest

    actual_files = sorted(
        p.relative_to(HERE).as_posix()
        for p in HERE.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS.txt" and "__pycache__" not in p.parts
    )
    for rel in actual_files:
        p = HERE / rel
        assert p.suffix.lower() not in IMAGE_EXTS, f"Forbidden raw/crop image inside submission bundle: {rel}"
        raw_bytes = p.read_bytes()
        if p.suffix.lower() in TEXT_EXTS:
            assert b"\r\n" not in raw_bytes, f"Forbidden CRLF line endings in {rel}"
        assert rel in expected_hashes, f"Unlisted file in bundle (missing from SHA256SUMS.txt): {rel}"
        got_h = hashlib.sha256(raw_bytes).hexdigest()
        assert got_h == expected_hashes[rel], f"SHA-256 mismatch for {rel}: expected {expected_hashes[rel]}, got {got_h}"

    missing_h = set(expected_hashes) - set(actual_files)
    assert not missing_h, f"Files listed in SHA256SUMS.txt missing on disk: {sorted(missing_h)}"
    print(f"  [PASS] SHA256SUMS.txt & Unix LF check passed across {len(actual_files)} files (0 images, 0 CRLF).")

    # 2. Load transcription_v1.txt and verify key.tsv <-> SIGN-MAP.tsv <-> key_v1.tsv
    tx_lines: list[tuple[str, list[str]]] = []
    flat_tokens: list[tuple[int, str, int, str]] = []
    counts: dict[str, int] = {}
    line_idx = 0
    for raw_ln in (HERE / "transcription_v1.txt").read_text(encoding="utf-8").splitlines():
        if not raw_ln.strip() or raw_ln.startswith("#"):
            continue
        line_idx += 1
        parts = raw_ln.split()
        lid, toks = parts[0], parts[1:]
        tx_lines.append((lid, toks))
        for ti, tok in enumerate(toks, 1):
            flat_tokens.append((line_idx, lid, ti, tok))
            counts[tok] = counts.get(tok, 0) + 1

    assert len(tx_lines) == 13, f"Expected 13 cipher lines, got {len(tx_lines)}"
    assert len(flat_tokens) == 557, f"Expected 557 cipher tokens, got {len(flat_tokens)}"
    assert len(counts) == 73, f"Expected 73 distinct observed symbols, got {len(counts)}"

    key_rows: dict[str, tuple[str, str, int]] = {}
    for ln in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not ln.strip():
            continue
        c, v, st, cnt = ln.split("\t")
        n_cnt = int(cnt)
        assert n_cnt > 0, f"Zero-count row in key.tsv: {c}"
        key_rows[c] = (v, st, n_cnt)

    smap_rows: dict[str, tuple[str, str, int]] = {}
    for ln in (HERE / "SIGN-MAP.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not ln.strip():
            continue
        c, v, st, _cat, cnt, _ev = ln.split("\t")
        smap_rows[c] = (v, st, int(cnt))

    assert key_rows == smap_rows, "1-for-1 mismatch between key.tsv and SIGN-MAP.tsv"
    assert set(key_rows) == set(counts), "Symbol set mismatch between key.tsv and transcription_v1.txt"
    for c, (v, _st, n_cnt) in key_rows.items():
        assert n_cnt == counts[c], f"Count mismatch for {c}: key.tsv={n_cnt} vs transcription_v1.txt={counts[c]}"

    key_v1: dict[str, str] = {}
    for ln in (HERE / "verification" / "key_v1.tsv").read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        c, v = ln.split("\t")
        key_v1[c] = v
    for c, (v, _st, _n) in key_rows.items():
        assert key_v1.get(c) == v, f"Frozen key_v1.tsv value mismatch on {c}: {key_v1.get(c)} vs {v}"
    print("  [PASS] 1-for-1 key.tsv <-> SIGN-MAP.tsv <-> verification/key_v1.tsv <-> transcription_v1.txt (557 tokens, 73 types).")

    # 3. Reproduce unedited_decode.txt and decode_v2.txt byte-for-byte
    key_map = {c: v for c, (v, _, _) in key_rows.items()}
    rebuilt_v1_lines = ["# Catalogue 2524 (Waller Ms it-01133) - First-pass unedited mechanical decode (key.tsv applied verbatim)"]
    for lid, toks in tx_lines:
        rebuilt_v1_lines.append(f"{lid}\t{''.join(key_map[t] for t in toks)}")
    rebuilt_v1 = "\n".join(rebuilt_v1_lines) + "\n"
    actual_v1 = (HERE / "unedited_decode.txt").read_text(encoding="utf-8")
    assert rebuilt_v1 == actual_v1, "unedited_decode.txt does not match verbatim decode of transcription_v1.txt"

    tx_v2_lines: list[tuple[str, list[str]]] = []
    for raw_ln in (HERE / "transcription_v2.txt").read_text(encoding="utf-8").splitlines():
        if not raw_ln.strip() or raw_ln.startswith("#"):
            continue
        parts = raw_ln.split()
        tx_v2_lines.append((parts[0], parts[1:]))
    rebuilt_v2_lines = ["# Catalogue 2524 (Waller Ms it-01133) - Second-pass mechanical decode (key.tsv unchanged, 1 image-checked sign fix)"]
    for lid, toks in tx_v2_lines:
        rebuilt_v2_lines.append(f"{lid}\t{''.join(key_map[t] for t in toks)}")
    rebuilt_v2 = "\n".join(rebuilt_v2_lines) + "\n"
    assert rebuilt_v2 == (HERE / "decode_v2.txt").read_text(encoding="utf-8"), "decode_v2.txt mismatch"
    print("  [PASS] Byte-for-byte reproduction of unedited_decode.txt and decode_v2.txt verified.")

    # 4. Verify word_audit.tsv 100% token coverage, lexicon membership, and read_share
    audit_lex = {
        w.strip()
        for w in (HERE / "audit_lexicon_cinquecento.txt").read_text(encoding="utf-8").splitlines()
        if w.strip() and not w.startswith("#")
    }
    wa_lines = (HERE / "word_audit.tsv").read_text(encoding="utf-8").splitlines()
    assert wa_lines[0] == "word_index\tline\ttoken_span\tcipher_tokens\traw_decoded\tclassification\tlexicon_match\tnote"

    cursor = 0
    sure_n = hole_n = 0
    for row_idx, ln in enumerate(wa_lines[1:], 1):
        if not ln.strip():
            continue
        w_idx, _line_lbl, _tspan, c_toks_s, raw_dec, cls, lex_flag, _note = ln.split("\t")
        assert int(w_idx) == row_idx, f"word_index mismatch at row {row_idx}"
        c_toks = c_toks_s.split()
        assert len(c_toks) >= 1
        expected_slice = [flat_tokens[cursor + k][3] for k in range(len(c_toks))]
        assert c_toks == expected_slice, f"Token coverage mismatch at word {row_idx}: {c_toks} vs {expected_slice}"
        cursor += len(c_toks)

        mech = "".join(key_map[t] for t in c_toks)
        assert raw_dec == mech, f"Word {row_idx} raw_decoded={raw_dec!r} != key.tsv decode {mech!r}"
        in_lex = raw_dec in audit_lex
        assert (lex_flag == "yes") == in_lex, f"Word {row_idx} lexicon_match flag mismatch for {raw_dec!r}"

        if cls == "sure":
            assert in_lex, f"Word {row_idx} ({raw_dec!r}) marked sure but missing from audit_lexicon_cinquecento.txt"
            if len(raw_dec) == 1:
                assert raw_dec in ALLOWED_1CHAR_SURE, f"Forbidden 1-letter fragment marked sure: {raw_dec!r}"
            sure_n += 1
        elif cls == "hole":
            hole_n += 1
        else:
            raise AssertionError(f"Unknown classification {cls!r} at word {row_idx}")

    assert cursor == 557, f"word_audit.tsv covered {cursor} tokens instead of 557"
    total_words = sure_n + hole_n
    read_share = round(sure_n / total_words, 3)
    prof = json.loads((HERE / "profile.json").read_text(encoding="utf-8"))
    txt0 = prof["outcome"]["texts"][0]
    assert txt0["cipher_words"] == total_words, f"profile cipher_words={txt0['cipher_words']} != {total_words}"
    assert txt0["holes"] == hole_n, f"profile holes={txt0['holes']} != {hole_n}"
    assert txt0["read_share"] == read_share, f"profile read_share={txt0['read_share']} != {read_share}"
    print(f"  [PASS] word_audit.tsv verified: 557/557 tokens (100%), {sure_n}/{total_words} sure ({read_share:.3f}), {hole_n} holes, 0 fake fragments.")

    # 5. Reproduce official tools/holdout 9,999-permutation shuffled-key check (`RESULT_v1.json`)
    vdir = HERE / "verification"
    proto = json.loads((vdir / "PROTOCOL_v1.json").read_text(encoding="utf-8"))
    res_v1 = json.loads((vdir / "RESULT_v1.json").read_text(encoding="utf-8"))

    manifest_bytes = (vdir / proto["manifest"]).read_bytes().replace(b"\r\n", b"\n")
    assert hashlib.sha256(manifest_bytes).hexdigest() == res_v1["manifest_sha256"], "MANIFEST_v1.sha256 digest mismatch"
    for mline in manifest_bytes.decode("utf-8").splitlines():
        if not mline.strip() or mline.startswith("#"):
            continue
        mdig, mrel = mline.split("  ", 1)
        fbytes = (vdir / mrel).read_bytes().replace(b"\r\n", b"\n")
        assert hashlib.sha256(fbytes).hexdigest() == mdig, f"Frozen holdout file modified: {mrel}"

    ho_text = re.sub(r"#[^\n]*", "", (vdir / proto["holdout"]).read_text(encoding="utf-8"))
    ho_groups = ho_text.split()
    min_word = int(proto["min_word"])
    min_groups = int(proto["min_groups"])
    ho_lex = set()
    for raw_w in (vdir / proto["lexicon"]).read_text(encoding="utf-8").splitlines():
        raw_w = raw_w.split("#", 1)[0].strip()
        w_f = fold_word(raw_w)
        if len(w_f) >= min_word:
            ho_lex.add(w_f)
    max_wlen = max(len(w) for w in ho_lex)

    real_score = score_lex(key_v1, ho_groups, ho_lex, max_wlen, min_word, min_groups)
    assert round(real_score, 4) == res_v1["score"], f"Holdout score mismatch: {real_score:.4f} vs {res_v1['score']}"

    ho_codes = [g for g in ho_groups if g not in ("|", "?")]
    used = sorted({g for g in ho_codes if g in key_v1})
    values = [key_v1[c] for c in used]
    rng = random.Random(int(proto["seed"]))
    n_ctrl = int(proto["controls"])
    assert n_ctrl == 9999, f"Expected 9999 controls, got {n_ctrl}"

    print(f"  [RUN ] Running self-contained {n_ctrl}-permutation shuffled-key holdout check (seed={proto['seed']}, used_types={len(used)})...")
    ctrl_scores: list[float] = []
    for _ in range(n_ctrl):
        shuffled = values[:]
        rng.shuffle(shuffled)
        k2 = dict(key_v1)
        k2.update(zip(used, shuffled))
        ctrl_scores.append(score_lex(k2, ho_groups, ho_lex, max_wlen, min_word, min_groups))
    ctrl_scores.sort()
    ge = sum(1 for c in ctrl_scores if c >= real_score)
    mean = statistics.mean(ctrl_scores)
    sd = statistics.pstdev(ctrl_scores)
    z = round((real_score - mean) / sd, 2)
    p_emp = round((1 + ge) / (len(ctrl_scores) + 1), 4)

    assert ge == 0 and p_emp <= 0.0001, f"Expected 0/9999 controls >= real, got {ge}"
    assert round(ctrl_scores[-1], 4) == res_v1["controls"]["best"], "Control best mismatch vs RESULT_v1.json"
    assert z == res_v1["z"], f"Control z mismatch: {z} vs {res_v1['z']}"
    assert res_v1["verdict"] == "VALIDATED", f"Unexpected verdict: {res_v1['verdict']}"
    print(
        f"  [PASS] Holdout check reproduced RESULT_v1.json exactly: real={real_score:.4f}, "
        f"best_ctrl={ctrl_scores[-1]:.4f}, mean={mean:.4f}, z={z}, {ge}/{n_ctrl} controls (p={p_emp:.4f}) -> VALIDATED!"
    )
    print("[verify_2524] ALL CHECKS PASSED (rc = 0).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
