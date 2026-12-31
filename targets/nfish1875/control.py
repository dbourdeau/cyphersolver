#!/usr/bin/env python3
"""Unbiased ciphertext-only key recovery and statistical control for nfish1875.

Uses ONLY the repository's external English character 4-gram model (lang/lm.py en-modern, order 4)
with zero target-specific phrases:
  1. Verifies the period-5 Index of Coincidence spike on the 247-letter ciphertext.
  2. Recovers the exact 5-shift vector [25, 19, 7, 14, 11] (keyword JASMIN) ciphertext-only via
     coordinate ascent on en-modern order 4 given the T1171 mixed alphabet WKFMHGONEVIDTUZSRPXBLAJQCY,
     on BOTH the reconciled transcription and the raw blind primary transcription.
  3. Compares the recovered key against 1,000 random period-5 shift vectors (using the same alphabet)
     and 1,000 random 26-letter Quagmire III alphabets (at shifts [25, 19, 7, 14, 11]).

Run from repository root:
    python3 targets/nfish1875/control.py
"""
import collections
import csv
import importlib.util
import math
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm  # noqa: E402

_spec = importlib.util.spec_from_file_location("nfish1875_decode", str(HERE / "decode.py"))
_d = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_d)


def mean_ic(ct, period):
    ics = []
    for k in range(period):
        col = ct[k::period]
        n = len(col)
        if n > 1:
            c = collections.Counter(col)
            ics.append(sum(v * (v - 1) for v in c.values()) / (n * (n - 1)))
    return sum(ics) / len(ics)


def decrypt_str(ct, alph, pos, shifts):
    p = len(shifts)
    return "".join(alph[(pos[c] - shifts[i % p]) % 26] for i, c in enumerate(ct))


def recover_shifts_ciphertext_only(ct, alph, pos, model):
    shifts = [0] * 5
    for _ in range(4):
        changed = False
        for k in range(5):
            best_s, best_sc = shifts[k], float("-inf")
            for s in range(26):
                shifts[k] = s
                sc = model.per_char(decrypt_str(ct, alph, pos, shifts).lower())
                if sc > best_sc:
                    best_sc, best_s = sc, s
            if best_s != shifts[k]:
                changed = True
            shifts[k] = best_s
        if not changed:
            break
    return shifts


def build_blind_primary_ct(ct):
    """Reconstruct the blind reader's primary transcription from work/readers.tsv."""
    chars = list(ct)
    reverted = 0
    with (HERE / "work" / "readers.tsv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            blind = row["reader2_blind"].strip().upper()
            rec = row["reconciled"].strip().upper()
            if blind == rec:
                continue
            m = re.match(r"G(\d+)\s+pos\s+(\d+)", row["group_pos"].strip())
            assert m, f"unexpected group_pos: {row['group_pos']}"
            idx = (int(m.group(1)) - 1) * 5 + (int(m.group(2)) - 1)
            assert chars[idx] == rec, f"mismatch at {row['group_pos']}: {chars[idx]} != {rec}"
            chars[idx] = blind
            reverted += 1
    assert reverted == 8, f"expected 8 blind-primary differences, got {reverted}"
    return "".join(chars)


def main():
    alph, pos, true_shifts, kw = _d.load_key()
    groups = _d.load_groups("berlin-1875-12-07")
    ct = "".join(re.sub(r"[^A-Za-z]", "", g).upper() for g in groups)
    ct_blind = build_blind_primary_ct(ct)
    model = lm.load("en-modern", order=4)

    ic1 = mean_ic(ct, 1)
    ic5 = mean_ic(ct, 5)
    rec = recover_shifts_ciphertext_only(ct, alph, pos, model)
    assert rec == true_shifts, f"recovered {rec} != true {true_shifts}"

    ic5_blind = mean_ic(ct_blind, 5)
    rec_blind = recover_shifts_ciphertext_only(ct_blind, alph, pos, model)
    assert rec_blind == true_shifts, f"blind-primary recovered {rec_blind} != true {true_shifts}"

    true_pt = decrypt_str(ct, alph, pos, true_shifts).lower()
    true_sc = model.per_char(true_pt)
    blind_sc = model.per_char(decrypt_str(ct_blind, alph, pos, true_shifts).lower())

    rng = random.Random(18751207)
    N = 1000

    # Null 1: 1,000 random period-5 shift vectors on the same mixed alphabet
    null_sh = []
    for _ in range(N):
        sh = [rng.randrange(26) for _ in range(5)]
        null_sh.append(model.per_char(decrypt_str(ct, alph, pos, sh).lower()))
    mu1 = sum(null_sh) / N
    sd1 = math.sqrt(sum((x - mu1) ** 2 for x in null_sh) / N)
    z1 = (true_sc - mu1) / sd1
    b1 = sum(1 for x in null_sh if x >= true_sc)

    # Null 2: 1,000 random 26-letter mixed alphabets with shifts [25, 19, 7, 14, 11]
    letters = list(alph)
    null_al = []
    for _ in range(N):
        perm = letters[:]
        rng.shuffle(perm)
        a_str = "".join(perm)
        a_pos = {c: i for i, c in enumerate(a_str)}
        null_al.append(model.per_char(decrypt_str(ct, a_str, a_pos, true_shifts).lower()))
    mu2 = sum(null_al) / N
    sd2 = math.sqrt(sum((x - mu2) ** 2 for x in null_al) / N)
    z2 = (true_sc - mu2) / sd2
    b2 = sum(1 for x in null_al if x >= true_sc)

    print(f"Ciphertext: {len(ct)} letters | IC(1)={ic1:.4f}, IC(5)={ic5:.4f} (blind-primary IC(5)={ic5_blind:.4f})")
    print(f"Ciphertext-only LM recovery (en-modern order 4, reconciled)   : shifts={rec} (matches {kw})")
    print(f"Ciphertext-only LM recovery (en-modern order 4, blind-primary): shifts={rec_blind} (matches {kw}, score={blind_sc:.4f}/char)")
    print(f"True score (reconciled): {true_sc:.4f} per char")
    print(f"  vs {N} random 5-shift keys   : null={mu1:.4f} +/- {sd1:.4f}, z={z1:+.2f}, beats={b1}/{N}")
    print(f"  vs {N} random 26-alphabets   : null={mu2:.4f} +/- {sd2:.4f}, z={z2:+.2f}, beats={b2}/{N}")


if __name__ == "__main__":
    main()
