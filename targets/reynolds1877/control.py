#!/usr/bin/env python3
"""Unbiased ciphertext-only key recovery and statistical control for reynolds1877.

Uses ONLY standard A-Z Vigenere arithmetic and the repository's external English character 4-gram
model (lang/lm.py en-modern, order 4) with zero target-specific phrases:
  1. Verifies the period-4 Index of Coincidence spike across intact 5-letter groups at fixed group
     phase (5*g + j) mod period.
  2. Recovers the exact 4-letter keyword EVOJ (shifts [4, 21, 14, 9]) purely ciphertext-only via
     unigram-seeded beam search + coordinate ascent on en-modern order 4, on BOTH the reconciled
     transcription and the raw blind primary transcription.
  3. Compares EVOJ against 1,000 random period-4 keys and wrong group-phase alignments.

Run from repository root:
    python3 targets/reynolds1877/control.py
"""
import collections
import csv
import importlib.util
import itertools
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("reynolds1877_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)

EN_FREQ = {
    "A": 0.0817, "B": 0.0149, "C": 0.0278, "D": 0.0425, "E": 0.1270, "F": 0.0223,
    "G": 0.0202, "H": 0.0609, "I": 0.0697, "J": 0.0015, "K": 0.0077, "L": 0.0403,
    "M": 0.0241, "N": 0.0675, "O": 0.0751, "P": 0.0193, "Q": 0.0010, "R": 0.0599,
    "S": 0.0633, "T": 0.0906, "U": 0.0276, "V": 0.0098, "W": 0.0236, "X": 0.0015,
    "Y": 0.0197, "Z": 0.0007,
}


def intact_pairs(groups):
    """Return (phase_index, letter_ord) for intact 5-letter groups and the final 4-letter group."""
    pts = []
    for g_idx, g in enumerate(groups):
        if len(g) != 5 and g_idx != len(groups) - 1:
            continue
        base = 5 * g_idx
        for j, ch in enumerate(g.upper()):
            if "A" <= ch <= "Z":
                pts.append((base + j, ord(ch) - 65))
    return pts


def group_aligned_ic(groups, period):
    cols = [[] for _ in range(period)]
    for pos_idx, c in intact_pairs(groups):
        cols[pos_idx % period].append(c)
    ics = []
    for col in cols:
        n = len(col)
        if n > 1:
            cnt = collections.Counter(col)
            ics.append(sum(v * (v - 1) for v in cnt.values()) / (n * (n - 1)))
    return sum(ics) / len(ics)


def decrypt_intact(pts, shifts):
    p = len(shifts)
    return "".join(chr((c - shifts[pos_idx % p]) % 26 + 65) for pos_idx, c in pts)


def recover_key_ct_only(groups, model, period=4):
    pts = intact_pairs(groups)
    cols = [[] for _ in range(period)]
    for pos_idx, c in pts:
        cols[pos_idx % period].append(c)
    top_per_col = []
    for col in cols:
        ranked = sorted(
            ((sum(math.log(EN_FREQ[chr((c - s) % 26 + 65)]) for c in col), s) for s in range(26)),
            reverse=True,
        )
        top_per_col.append([s for _, s in ranked[:4]])
    best_sc, best_sh = float("-inf"), None
    runner_sc, runner_sh = float("-inf"), None
    for cand in itertools.product(*top_per_col):
        sc = model.per_char(decrypt_intact(pts, cand).lower())
        if sc > best_sc:
            runner_sc, runner_sh = best_sc, best_sh
            best_sc, best_sh = sc, list(cand)
        elif sc > runner_sc:
            runner_sc, runner_sh = sc, list(cand)
    # 2-pass coordinate refinement
    for _ in range(2):
        for k in range(period):
            for s in range(26):
                cand = list(best_sh)
                cand[k] = s
                sc = model.per_char(decrypt_intact(pts, cand).lower())
                if sc > best_sc:
                    best_sc, best_sh = sc, cand
    return best_sh, best_sc, runner_sh, runner_sc


def build_blind_primary_groups(groups):
    out = [list(g) for g in groups]
    reverted = 0
    with (HERE / "work" / "readers.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["status"].strip() != "reconciled_alt":
                continue
            m = re.match(r"G(\d+)\s+pos\s+(\d+)", row["group_pos"].strip())
            assert m, f"unexpected group_pos: {row['group_pos']}"
            gi = int(m.group(1)) - 1
            pi = int(m.group(2)) - 1
            rec = row["reconciled"].strip()
            blind = row["reader2_blind"].strip()
            assert out[gi][pi].upper() == rec.upper(), f"mismatch at {row['group_pos']}"
            out[gi][pi] = blind
            reverted += 1
    assert reverted == 4, f"expected 4 blind-primary differences, got {reverted}"
    return ["".join(g) for g in out]


def main():
    _alph, _pos, expected_shifts, expected_kw = _d.load_key()
    groups = _d.load_groups("bangkok-1877-01-31")
    blind_groups = build_blind_primary_groups(groups)
    model = lm.load("en-modern", order=4)

    print("1. Group-aligned Index of Coincidence (intact groups, blind primary):")
    ics = {}
    for p in range(1, 11):
        ics[p] = group_aligned_ic(blind_groups, p)
        print(f"   period {p:2d}: IC = {ics[p]:.4f}")
    assert ics[4] == max(ics.values()), "period 4 must be the peak IC"

    print("\n2. Pure ciphertext-only period-4 key recovery (en-modern order 4):")
    for label, glist in [("Reconciled", groups), ("Blind primary", blind_groups)]:
        sh, sc, rsh, rsc = recover_key_ct_only(glist, model, period=4)
        kw = "".join(chr(x + 65) for x in sh)
        rkw = "".join(chr(x + 65) for x in rsh)
        print(f"   {label:14s}: recovered = {kw} ({sh}), score = {sc:.4f}/char; runner-up = {rkw} ({rsc:.4f}/char, margin = +{sc - rsc:.4f})")
        assert sh == expected_shifts, f"{label} recovered {kw}, expected {expected_kw}"

    print("\n3. Random period-4 key null test (N = 1,000, en-modern order 4):")
    rng = random.Random(20261230)
    for label, glist in [("Reconciled", groups), ("Blind primary", blind_groups)]:
        pts = intact_pairs(glist)
        true_sc = model.per_char(decrypt_intact(pts, expected_shifts).lower())
        rscores = [
            model.per_char(decrypt_intact(pts, [rng.randrange(26) for _ in range(4)]).lower())
            for _ in range(1000)
        ]
        mu = sum(rscores) / len(rscores)
        sd = math.sqrt(sum((x - mu) ** 2 for x in rscores) / len(rscores))
        z = (true_sc - mu) / sd
        beats = sum(1 for x in rscores if x >= true_sc)
        print(f"   {label:14s}: EVOJ = {true_sc:.4f}/char vs null {mu:.4f} +/- {sd:.4f} (z = +{z:.2f}, beats = {beats}/1000)")
        assert beats == 0

    print("\n4. Why continuous-stream decoding failed in February 1877 (phase-shift diagnostic):")
    # Decrypting continuously without group-boundary reset (as a 1877 clerk would):
    stream = "".join(ch.upper() for g in groups for ch in g if ch.isalpha())
    cont_pt = "".join(chr((ord(c) - 65 - expected_shifts[i % 4]) % 26 + 65) for i, c in enumerate(stream))
    cont_sc = model.per_char(cont_pt.lower())
    rec_sc = model.per_char(decrypt_intact(intact_pairs(groups), expected_shifts).lower())
    print(f"   Group-aligned EVOJ: {rec_sc:.4f}/char vs naive continuous EVOJ: {cont_sc:.4f}/char (delta = +{rec_sc - cont_sc:.4f}/char)")
    assert rec_sc > cont_sc + 2.0
    print("\nALL CONTROLS PASSED.")


if __name__ == "__main__":
    main()
