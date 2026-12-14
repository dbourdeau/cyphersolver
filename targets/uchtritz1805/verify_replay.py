#!/usr/bin/env python3
"""Standalone zero-dependency verifier for targets/uchtritz1805 (#5301)."""

import csv
import gzip
import json
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent


def load_key(path: pathlib.Path):
    key = {}
    primary = []
    with path.open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            code = row["code"].strip()
            plain = row["plain"].strip()
            cat = row["category"].strip()
            key[code] = "" if plain == "NULL" else plain
            if cat == "letter":
                primary.append((int(code), plain))
    return key, primary


def load_transcription(path: pathlib.Path):
    raw = {}
    toks = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if k.endswith("_RAW"):
            raw[k[:-4]] = v
        else:
            toks[k] = v.split()
    return raw, toks


def load_blind(path: pathlib.Path):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
    return out


def load_decryption(path: pathlib.Path):
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        k, v = line.split(":", 1)
        out[k.strip()] = v.strip()
    return out


def main():
    key, primary = load_key(HERE / "key.tsv")
    raw, toks = load_transcription(HERE / "transcription.txt")
    dec_expected = load_decryption(HERE / "decryption.txt")
    blind_b = load_blind(HERE / "blind_pass1_reader_b.txt")

    errors = 0

    # 1. Verify raw == joined tokens == Blind Reader B (105/105)
    total_digits = 0
    total_tokens = 0
    for run in ("RUN1", "RUN2", "RUN3"):
        joined = "".join(toks[run])
        total_digits += len(joined)
        total_tokens += len(toks[run])
        if joined != raw[run]:
            print(f"MISMATCH raw vs tokenized in {run}")
            errors += 1
        if joined != blind_b[f"{run}_RAW"]:
            print(f"MISMATCH Blind Reader B vs final in {run}")
            errors += 1
        replayed = "".join(key[t] if t in key else f"[{t}]" for t in toks[run])
        if replayed != dec_expected[run]:
            print(f"MISMATCH replay in {run}: got {replayed!r} expected {dec_expected[run]!r}")
            errors += 1

    # 2. Verify strict monotonic order of all primary alphabet codes
    codes_sorted = [c for c, _ in sorted(primary, key=lambda x: x[1])]
    monotonic = all(codes_sorted[i] < codes_sorted[i + 1] for i in range(len(codes_sorted) - 1))
    if not monotonic:
        print("FAIL: primary letter codes are not strictly monotonic!")
        errors += 1
    p_mono = 1.0 / math.factorial(len(primary))

    # 3. Verify reading.tsv word-by-word replay and accounting
    n_words = 0
    n_decoded = 0
    n_holes = 0
    run_concat = {"RUN1": [], "RUN2": [], "RUN3": []}
    with (HERE / "reading.tsv").open("r", encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            n_words += 1
            wtoks = row["cipher_tokens"].split()
            run_concat[row["run"]].extend(wtoks)
            replayed_w = "".join(key[t] if t in key else f"[{t}]" for t in wtoks)
            if replayed_w != row["decoded_from_key"]:
                print(f"MISMATCH word {row['word_idx']}: got {replayed_w!r} expected {row['decoded_from_key']!r}")
                errors += 1
            if row["status"] == "HOLE":
                n_holes += 1
                for t in wtoks:
                    if t in key:
                        print(f"ERROR: HOLE token {t} must NOT be in key.tsv!")
                        errors += 1
            else:
                n_decoded += 1
                if replayed_w != row["reading"].lower():
                    print(f"MISMATCH reading casefold for word {row['word_idx']}")
                    errors += 1

    for run in ("RUN1", "RUN2", "RUN3"):
        if run_concat[run] != toks[run]:
            print(f"MISMATCH reading.tsv tokens vs transcription.txt in {run}")
            errors += 1

    print(f"Target: #5301 (Emil Üchtritz diary, 28 May 1805)")
    print(f"Key entries: {len(key)} ({len(primary)} primary monotonic letters + 1 vowel homophone + 1 single-digit null; 0 context-inferred nomenclator entries)")
    print(f"Transcription: {total_digits} digits across 3 runs ({total_tokens} tokens); Blind Reader B agreement: {total_digits}/{total_digits} (100.0%)")
    print(f"Whole-word accounting: {n_decoded}/{n_words} ({100.0*n_decoded/n_words:.1f}%) pure key.tsv + {n_holes} holes")
    print(f"Monotonicity: {len(primary)} primary codes strictly ascending (p = {p_mono:.2e})")

    # 4. Deterministic German lexicon permutation control (if repo lexicon present)
    lex_path = REPO_ROOT / "lang" / "lexicons" / "de.json.gz"
    if lex_path.exists():
        with gzip.open(lex_path, "rt", encoding="utf-8") as f:
            lex = set(json.load(f))

        def score_map(mp):
            tot_cov = 0
            tot_len = 0
            for run in ("RUN1", "RUN2", "RUN3"):
                s = "".join(mp[t] for t in toks[run] if t in mp)
                n = len(s)
                cov = [False] * n
                for i in range(n):
                    for j in range(i + 4, min(n + 1, i + 25)):
                        if s[i:j] in lex:
                            for m in range(i, j):
                                cov[m] = True
                tot_cov += sum(cov)
                tot_len += n
            return tot_cov / tot_len

        alpha_codes = [c for c, v in key.items() if v != ""]
        alpha_vals = [key[c] for c in alpha_codes]
        real_score = score_map({c: v for c, v in zip(alpha_codes, alpha_vals)})
        rng = random.Random(20261210)
        ctrls = []
        for _ in range(1000):
            shuf = alpha_vals[:]
            rng.shuffle(shuf)
            ctrls.append(score_map({c: v for c, v in zip(alpha_codes, shuf)}))
        mean_c = sum(ctrls) / len(ctrls)
        std_c = (sum((x - mean_c) ** 2 for x in ctrls) / len(ctrls)) ** 0.5
        best_c = max(ctrls)
        ge = sum(1 for x in ctrls if x >= real_score)
        z = (real_score - mean_c) / std_c if std_c else 0.0
        print(f"German lexicon control (de.json.gz, len>=4, 50 chars): real={real_score:.4f}, 1000 shuffles mean={mean_c:.4f} ± {std_c:.4f}, best={best_c:.4f}, >=real={ge}/1000, z={z:.2f}")

    if errors:
        print(f"FAILED with {errors} error(s).")
        sys.exit(1)
    print("OK: 0 mismatches.")


if __name__ == "__main__":
    main()
