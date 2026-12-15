#!/usr/bin/env python3
"""
Standalone zero-dependency replay verifier for #2570 (Martin Chemnitz -> King Gustav II Adolf,
Nuremberg, 7 December 1631; Riksarkivet SE/RA/1133/1133.07/4 (C), R0000624, images 00055-00056).

Verifies:
  1. Every token in reading_00055_00056.tsv exists in key_chemnitz_1631.tsv.
  2. Applying key_chemnitz_1631.tsv token-by-token reproduces key_output verbatim (0 mismatches).
  3. Every non-hole word matches key_output verbatim; all holes are explicitly marked.
  4. Reports exact word counts for pure W (glossed 00057R/00058L) and W+S (glossed + holdout-v2 structural table).
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    key = {}
    prov = {}
    with open(os.path.join(HERE, "key_chemnitz_1631.tsv"), encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            key[row["code"].strip()] = row["value"].strip()
            prov[row["code"].strip()] = row["provenance"].strip()

    mismatches = 0
    total_words = 0
    total_tokens = 0
    pure_w = 0
    sure_ws = 0
    holes = []

    with open(os.path.join(HERE, "reading_00055_00056.tsv"), encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            total_words += 1
            toks = row["groups"].split()
            total_tokens += len(toks)
            missing = [t for t in toks if t not in key]
            if missing:
                print(f"MISSING KEY CODE at word {row['word_idx']}: {missing}")
                mismatches += 1
                continue
            replayed = "".join(key[t] for t in toks)
            if replayed != row["key_output"]:
                print(f"REPLAY MISMATCH at word {row['word_idx']}: {replayed!r} != {row['key_output']!r}")
                mismatches += 1
            t_provs = [prov[t] for t in toks]
            is_slip = "{" in row["reading"]
            if row["status"] == "sure":
                if is_slip or "I" in t_provs:
                    print(f"STATUS ERROR at word {row['word_idx']}: marked sure despite slip/I")
                    mismatches += 1
                if replayed != row["reading"].lower():
                    print(f"READING MISMATCH at word {row['word_idx']}: {replayed!r} != {row['reading']!r}")
                    mismatches += 1
                sure_ws += 1
                if "S" not in t_provs:
                    pure_w += 1
            else:
                holes.append((row["word_idx"], row["page"], row["line"], row["reading"], replayed, row["provenance"]))

    print(f"Verified {total_words} cipher words ({total_tokens} tokens), {mismatches} mismatches.")
    print(f"  Pure W (00057R/00058L glosses only): {pure_w}/{total_words} ({100*pure_w/total_words:.1f}%)")
    print(f"  W + S (glossed + holdout-v2 structural +24/+24/+23): {sure_ws}/{total_words} ({100*sure_ws/total_words:.1f}%)")
    print(f"  Holes ({len(holes)}): " + ", ".join(f"{h[3]} ({h[1]} {h[2]}, {h[5]})" for h in holes))
    if mismatches:
        sys.exit(1)


if __name__ == "__main__":
    main()
