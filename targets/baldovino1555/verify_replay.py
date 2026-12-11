#!/usr/bin/env python3
"""Standalone zero-dependency replay and integrity verifier for targets/baldovino1555 (#2345)."""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_key(path):
    key = {}
    with open(path, encoding="utf-8") as f:
        header = None
        for line in f:
            line = line.rstrip("\r\n")
            if not line or line.startswith("#"):
                continue
            parts = line.split("\t")
            if header is None and parts[0] == "code":
                header = parts
                continue
            code, val = parts[0], parts[1]
            if code in key:
                raise SystemExit(f"Duplicate key entry: {code}")
            key[code] = val
    return key


def main():
    key = load_key(os.path.join(HERE, "key.tsv"))
    words_path = os.path.join(HERE, "words_c678v_c679r.tsv")

    total_words = 0
    total_tokens = 0
    mismatches = 0
    counts_by_status = {}
    counts_by_block = {"B1": {"total": 0, "W": 0}, "B2": {"total": 0, "W": 0}}
    holes = []

    with open(words_path, encoding="utf-8") as f:
        header = next(f).rstrip("\r\n").split("\t")
        for n, line in enumerate(f, 2):
            line = line.rstrip("\r\n")
            if not line:
                continue
            row = dict(zip(header, line.split("\t")))
            total_words += 1
            toks = [t for t in row["groups"].split() if t != "/"]
            total_tokens += len(toks)
            replayed = "".join(key.get(t, f"[{t}]") for t in toks)
            if replayed != row["key_output"]:
                mismatches += 1
                print(
                    f"MISMATCH line {n} word {row['word_idx']} ({row['line']}): "
                    f"replayed={replayed!r} != table={row['key_output']!r}"
                )
            st = row["status"]
            counts_by_status[st] = counts_by_status.get(st, 0) + 1
            blk = row["block"]
            counts_by_block[blk]["total"] += 1
            if st == "W":
                counts_by_block[blk]["W"] += 1
            if st != "W":
                holes.append((row["word_idx"], row["block"], row["line"], st, row["groups"], row["key_output"], row["reading"]))

    w_cnt = counts_by_status.get("W", 0)
    print(f"Key entries (100% period-witnessed): {len(key)}")
    print(f"Total cipher words replayed:         {total_words} ({total_tokens} tokens, {mismatches} mismatches)")
    print(f"Pure period-witnessed W words:       {w_cnt}/{total_words} ({100.0 * w_cnt / total_words:.1f}%)")
    for blk in ("B1", "B2"):
        b = counts_by_block[blk]
        print(f"  {blk}: {b['W']}/{b['total']} pure W ({100.0 * b['W'] / b['total']:.1f}%)")
    print(f"Status breakdown:                    {dict(sorted(counts_by_status.items()))}")
    print("\nNon-W words (explicit holes, gutter-affected AC, and manuscript slips):")
    for h in holes:
        print(f"  #{h[0]} {h[1]} {h[2]} [{h[3]}]: groups={h[4]!r} -> {h[5]!r} ({h[6]})")

    # Report holdout verification JSON results verbatim
    for v in ("RESULT_v1.json", "RESULT_v2.json"):
        rp = os.path.join(HERE, "verification", v)
        if os.path.exists(rp):
            r = json.load(open(rp, encoding="utf-8"))
            print(
                f"\nHoldout {v}: metric={r['metric']}, groups={r['groups']}, "
                f"score={r['score']}, ctrl_best={r['controls']['best']}, "
                f"ctrl_mean={r['controls']['mean']}, z={r['z']}, "
                f"ge={r['controls']['at_or_above_real']}/{r['controls']['n']}, "
                f"verdict={r['verdict']}"
            )

    if mismatches:
        sys.exit(1)
    print("\nALL REPLAY CHECKS PASSED (0 mismatches).")


if __name__ == "__main__":
    main()
