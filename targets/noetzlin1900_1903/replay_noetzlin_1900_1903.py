#!/usr/bin/env python3
"""Deterministic standalone replay for Noetzlin-Limantour 1900 & 1903 telegrams
(Cat. #10764, #10773, #10774, #10775) plus the 1901 CLAVE sheet
(CEHM-Carso, CDLIV.2a.1901.11.24246).

Status: decoded in part, not read.
Matches are reported against targets/noetzlin1907/key_1908.tsv (AI-transcribed
from contemporary 1908 decode lists without human review; 0.799 blind
second-reader clear-value agreement on a 10% sample). "Exact" means
"matches key_1908.tsv", not "confirmed".

MIT License
Copyright (c) 2026 Dan Bourdeau and contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
import unicodedata


STEM_ROOTS = {
    "foliaces": "foliace",
    "declorees": "declorera",
    "debrutiez": "debrutir",
    "rancidite": "rancidites",
    "tissez": "tisser",
    "stridais": "stride",
    "chevaliez": "chevale",
}

SLIP_TARGETS = {
    "carapacon": "caparacon",
}

CLAVE_1901_SLIP_TARGETS = {
    "cloitzage": "cloitrage",
}

# Clear-French pass-through token whose key_1908.tsv entry is a misaligned
# multi-word line ("Ne peus encore vous") with no standalone "ne" gloss.
KNOWN_MISALIGNED_PLAIN = {
    "ne": "ne peus encore vous",
}


def norm(s: str) -> str:
    return "".join(
        ch for ch in unicodedata.normalize("NFKD", s.lower())
        if not unicodedata.combining(ch)
    ).strip()


def norm_alpha(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", norm(s)).strip()


def binom_tail(k: int, n: int, p: float) -> float:
    return sum(
        math.comb(n, i) * (p ** i) * ((1.0 - p) ** (n - i))
        for i in range(k, n + 1)
    )


def is_single_transposition(a: str, b: str) -> bool:
    """True iff a and b differ by swapping exactly one pair of positions."""
    if len(a) != len(b):
        return False
    diffs = [i for i in range(len(a)) if a[i] != b[i]]
    return (
        len(diffs) == 2
        and a[diffs[0]] == b[diffs[1]]
        and a[diffs[1]] == b[diffs[0]]
    )


def hamming(a: str, b: str) -> int:
    if len(a) != len(b):
        return max(len(a), len(b))
    return sum(1 for x, y in zip(a, b) if x != y)


def load_key(path: str) -> dict[str, dict[str, str]]:
    table: dict[str, dict[str, str]] = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            parts = line.split("\t")
            code_norm = norm(parts[0])
            vals_raw = parts[1]
            vals_clean = [
                norm_alpha(re.sub(r"×\d+$", "", seg))
                for seg in vals_raw.split(" | ")
            ]
            table[code_norm] = {
                "code": parts[0],
                "vals_raw": vals_raw,
                "vals_clean": vals_clean,
                "pages": parts[2] if len(parts) > 2 else "",
                "kind": parts[3] if len(parts) > 3 else "",
            }
    return table


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(
        description="Replay Noetzlin 1900-1903 & 1901 CLAVE matches against key_1908.tsv."
    )
    ap.add_argument(
        "--data",
        default=os.path.join(here, "noetzlin_1900_1903_verified.json"),
        help="Path to noetzlin_1900_1903_verified.json",
    )
    ap.add_argument(
        "--key",
        default=os.path.join(here, "..", "noetzlin1907", "key_1908.tsv"),
        help="Path to targets/noetzlin1907/key_1908.tsv",
    )
    args = ap.parse_args()

    key = load_key(args.key)
    with open(args.data, encoding="utf-8") as fh:
        data = json.load(fh)

    errors: list[str] = []
    counts = {
        "exact-code": 0,
        "exact-plain": 0,
        "clear-french": 0,
        "stem": 0,
        "slip": 0,
        "open": 0,
    }
    uniq_exact_code: set[str] = set()
    uniq_nonplain: set[str] = set()

    print("Status: decoded in part, not read")
    print("Note: matches are against AI-transcribed key_1908.tsv (not human-reviewed).")
    print("\n=== 1900 & 1903 TELEGRAM REPLAY ===")
    for tg in data["telegrams"]:
        cid = tg["cat_id"]
        tg_n = len(tg["units"])
        tg_att = 0
        for tok, gloss, tag, _note in tg["units"]:
            nk = norm(tok)
            counts[tag] = counts.get(tag, 0) + 1
            if tag not in ("exact-plain", "clear-french"):
                uniq_nonplain.add(nk)

            if tag == "exact-code":
                row = key.get(nk)
                if not row or row["kind"] == "plain":
                    errors.append(f"#{cid} {tok}: expected non-plain match in key_1908.tsv, got {row}")
                else:
                    gn = norm_alpha(gloss)
                    if gn not in row["vals_clean"]:
                        errors.append(f"#{cid} {tok}: gloss {gloss!r} ({gn!r}) not in {row['vals_clean'][:6]}")
                    uniq_exact_code.add(nk)
                    tg_att += 1
            elif tag == "exact-plain":
                row = key.get(nk)
                if not row or "plain" not in row["kind"]:
                    errors.append(f"#{cid} {tok}: expected plain match in key_1908.tsv, got {row}")
                elif nk in KNOWN_MISALIGNED_PLAIN:
                    errors.append(f"#{cid} {tok}: misaligned plain entry must be classified clear-french")
                else:
                    tg_att += 1
            elif tag == "clear-french":
                if nk in key:
                    if nk in KNOWN_MISALIGNED_PLAIN:
                        row = key[nk]
                        if KNOWN_MISALIGNED_PLAIN[nk] not in row["vals_clean"]:
                            errors.append(f"#{cid} {tok}: expected misaligned line {KNOWN_MISALIGNED_PLAIN[nk]!r}")
                    else:
                        errors.append(f"#{cid} {tok}: marked clear-french but exists in key_1908.tsv")
                tg_att += 1
            elif tag == "stem":
                root = STEM_ROOTS.get(nk)
                if nk in key:
                    errors.append(f"#{cid} {tok}: marked stem but exact key exists")
                elif not root or root not in key:
                    errors.append(f"#{cid} {tok}: missing stem root {root!r} in key_1908.tsv")
                else:
                    tg_att += 1
            elif tag == "slip":
                target = SLIP_TARGETS.get(nk)
                if not target or target not in key or not is_single_transposition(nk, target):
                    errors.append(f"#{cid} {tok}: invalid metathesis slip target {target!r}")
                else:
                    tg_att += 1
            elif tag == "open":
                if nk in key:
                    errors.append(f"#{cid} {tok}: marked open but exists in key_1908.tsv")
            else:
                errors.append(f"#{cid} {tok}: unknown tag {tag!r}")

        print(f"  #{cid} ({tg['date']}): matching {tg_att}/{tg_n} ({100.0 * tg_att / tg_n:.1f}%)")

    # Verify number-code bracket anchors in key_1908.tsv
    for code, expected_num in [
        ("oscar", "90"),
        ("ostensoir", "150"),
        ("ouistiti", "500"),
        ("oustiti", "500"),
        ("outrage", "800"),
        ("paganini", "7 500"),
    ]:
        row = key.get(code)
        if not row or expected_num not in row["vals_clean"]:
            errors.append(f"Number anchor {code}={expected_num} missing from key_1908.tsv: {row}")

    print("\n=== 1901 CLAVE CROSS-CHECK (CDLIV.2a.1901.11.24246) ===")
    c_exact = 0
    c_slip = 0
    for tok, pt, st in data["decoder_1901_24246_crossval"]:
        nk = norm(tok)
        np_val = norm_alpha(pt)
        if st == "exact":
            row = key.get(nk)
            if not row or np_val not in row["vals_clean"]:
                errors.append(f"d24246 {tok}: expected key_1908.tsv match {pt!r}, got {row}")
            else:
                c_exact += 1
                print(f"  MATCH  {tok:11s} -> {pt}")
        elif st == "slip_1908":
            target = CLAVE_1901_SLIP_TARGETS.get(nk)
            row = key.get(target) if target else None
            if not row or np_val not in row["vals_clean"] or hamming(nk, target) != 1:
                errors.append(f"d24246 {tok}: invalid 1-char slip target {target!r} -> {row}")
            else:
                c_slip += 1
                print(f"  SLIP   {tok:11s} -> {pt} (1-char z->r for {target}, p. {row['pages']})")
        else:
            errors.append(f"d24246 {tok}: unexpected status {st!r}")

    tot_n = sum(counts.values())
    tot_exact = counts["exact-code"] + counts["exact-plain"]
    tot_ec = tot_exact + counts["clear-french"]
    tot_att = tot_ec + counts["stem"] + counts["slip"]

    n_key_total = len(key)
    n_key_code = sum(1 for v in key.values() if "code" in v["kind"])
    n_key_nonplain = sum(1 for v in key.values() if v["kind"] != "plain")

    k_u = len(uniq_exact_code)
    n_u = len(uniq_nonplain)
    p10_all = binom_tail(k_u, n_u, n_key_total / 10000.0)
    p50_all = binom_tail(k_u, n_u, n_key_total / 50000.0)
    p10_nonplain = binom_tail(k_u, n_u, n_key_nonplain / 10000.0)
    p50_nonplain = binom_tail(k_u, n_u, n_key_nonplain / 50000.0)
    p10_code = binom_tail(k_u, n_u, n_key_code / 10000.0)
    p50_code = binom_tail(k_u, n_u, n_key_code / 50000.0)

    print("\n=== SUMMARY (CODE-ONLY HEADLINE FIRST) ===")
    print(f"  key_1908.tsv entries: {n_key_total} total | {n_key_code} code-bearing | {n_key_nonplain} non-plain")
    print(f"  Unique non-plain exact code types: {k_u}/{n_u}")
    print(f"  Binomial tail (1,586 code-bearing): p_10k={p10_code:.3e} | p_50k={p50_code:.3e}")
    print(f"  Binomial tail (1,782 non-plain):    p_10k={p10_nonplain:.3e} | p_50k={p50_nonplain:.3e}")
    print(f"  Binomial tail (2,857 conservative): p_10k={p10_all:.3e} | p_50k={p50_all:.3e}")
    print(
        f"  Tokens N={tot_n}: exact_key_1908={tot_exact} "
        f"(code={counts['exact-code']}, plain={counts['exact-plain']}), "
        f"clear_fr={counts['clear-french']} [incl. 'ne'], "
        f"stem={counts['stem']}, slip={counts['slip']}, open={counts['open']}"
    )
    print(f"  Strict exact+clear: {tot_ec}/{tot_n} ({100.0 * tot_ec / tot_n:.1f}%)")
    print(f"  Total matching (incl. stem+slip): {tot_att}/{tot_n} ({100.0 * tot_att / tot_n:.1f}%)")
    print(f"  1901 CLAVE (24246): {c_exact} matches + {c_slip} slip = {c_exact + c_slip}/10")

    if errors:
        print("\nFAILURES:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print("\nREPLAY_OK: 0 errors, matches key_1908.tsv reproducibly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
