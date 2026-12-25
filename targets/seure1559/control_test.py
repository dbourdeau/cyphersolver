#!/usr/bin/env python3
"""Deterministic control test for targets/seure1559 key_frozen_v1.tsv on f053-f055.

Reproduces the 21 Dec 2026 matched permuted-value control test run on the
DigiCert-timestamped transcription_f053-f055_heldout.tsv (1,394 signs) using
the frozen table key_frozen_v1.tsv (222 entries, built before post-test edits).

Changes vs. the original local script (blind_heldout_test.py):
  - Uses repo-relative paths (with optional CLI overrides for sparse checkouts).
  - Sorts the French lexicon and uses all alphabetic words >= 2 letters (43,505),
    and sorts active keys before shuffling, so results are 100% deterministic
    across runs and PYTHONHASHSEED values.
  - Never overwrites key_frozen_v1.tsv.

Note: The original blind_heldout_test.py used `list(words)[:40000]` and unsorted
`set(ho_toks)`, which introduced slight variance (~0.005) in 4-gram avg logP/char
depending on PYTHONHASHSEED.

Usage:
  python targets/seure1559/control_test.py
  python targets/seure1559/control_test.py --lexicon PATH --seure1558 PATH
"""
import argparse
import gzip
import hashlib
import json
import math
import pathlib
import random
import re
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_kv(path):
    kv = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if parts[0] == "code":
            continue
        kv[parts[0]] = parts[1] if len(parts) > 1 else ""
    return kv


def load_tsv(path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if "\t" in line:
            lid, raw = line.split("\t", 1)
            toks = [t for t in raw.split("|") if t]
            rows.append((lid, toks))
    return rows


def decode_tok(tok, mapping):
    if tok in mapping:
        return mapping[tok]
    if "/" in tok:
        first = tok.split("/", 1)[0]
        if first in mapping:
            return mapping[first]
    return ""


def sha256_lf(path):
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--frozen", type=pathlib.Path, default=HERE / "key_frozen_v1.tsv")
    ap.add_argument("--heldout", type=pathlib.Path, default=HERE / "transcription_f053-f055_heldout.tsv")
    ap.add_argument("--lexicon", type=pathlib.Path, default=ROOT / "lang" / "lexicons" / "fr.json.gz")
    ap.add_argument("--seure1558", type=pathlib.Path, default=ROOT / "targets" / "seure1558" / "KEY_AND_DECRYPTION.txt")
    ap.add_argument("--controls", type=int, default=200)
    ap.add_argument("--seed", type=int, default=20261221)
    args = ap.parse_args()

    kv = load_kv(args.frozen)
    print(f"Frozen key entries  : {len(kv)}")
    print(f"Frozen key SHA-256  : {sha256_lf(args.frozen)} (LF)")
    print(f"Held-out SHA-256    : {sha256_lf(args.heldout)} (LF)")

    fr_lex = json.loads(gzip.open(args.lexicon, "rt", encoding="utf-8").read())
    words = sorted(
        k.lower()
        for k in (fr_lex.keys() if isinstance(fr_lex, dict) else fr_lex)
        if len(k) >= 2 and k.isalpha()
    )
    words4 = {w for w in words if len(w) >= 4}

    ktxt = args.seure1558.read_text(encoding="utf-8")
    seure_stream = []
    for line in ktxt.splitlines():
        if "|" in line and not line.startswith(("http", "KEY")):
            parts = line.split("|")
            if all(p in ("\u2205", "\u232b", "[...]") or re.fullmatch(r"\[?[a-z]+\]?", p) for p in parts):
                s = "".join(p.strip("[]") for p in parts if p not in ("\u2205", "\u232b", "[...]"))
                if s:
                    seure_stream.append(s)
    seure_text = "".join(seure_stream)

    g4, g3, g2, g1 = Counter(), Counter(), Counter(), Counter()
    for w in words:
        for i in range(len(w)):
            g1[w[i]] += 1
            if i >= 1:
                g2[w[i - 1 : i + 1]] += 1
            if i >= 2:
                g3[w[i - 2 : i + 1]] += 1
            if i >= 3:
                g4[w[i - 3 : i + 1]] += 1
    for i in range(len(seure_text)):
        g1[seure_text[i]] += 20
        if i >= 1:
            g2[seure_text[i - 1 : i + 1]] += 20
        if i >= 2:
            g3[seure_text[i - 2 : i + 1]] += 20
        if i >= 3:
            g4[seure_text[i - 3 : i + 1]] += 20

    ctx3, ctx2, ctx1 = Counter(), Counter(), Counter()
    for k, v in g4.items():
        ctx3[k[:3]] += v
    for k, v in g3.items():
        ctx2[k[:2]] += v
    for k, v in g2.items():
        ctx1[k[:1]] += v
    tot1 = sum(g1.values())
    lp4 = {k: math.log((v + 0.05) / (ctx3[k[:3]] + 1.3)) for k, v in g4.items() if ctx3[k[:3]] >= 5}
    lp3 = {k: math.log((v + 0.05) / (ctx2[k[:2]] + 1.3)) for k, v in g3.items() if ctx2[k[:2]] >= 5}
    lp2 = {k: math.log((v + 0.05) / (ctx1[k[:1]] + 1.3)) for k, v in g2.items() if ctx1[k[:1]] >= 5}
    lp1 = {k: math.log((v + 1.0) / (tot1 + 26.0)) for k, v in g1.items()}

    def avg_lp(s):
        sc = 0.0
        n = len(s)
        for i in range(n):
            v = lp4.get(s[i - 3 : i + 1]) if i >= 3 else None
            if v is not None:
                sc += v
                continue
            v = lp3.get(s[i - 2 : i + 1]) if i >= 2 else None
            if v is not None:
                sc += v
                continue
            v = lp2.get(s[i - 1 : i + 1]) if i >= 1 else None
            if v is not None:
                sc += v
                continue
            sc += lp1.get(s[i], -7.0)
        return sc / max(1, n)

    def cov4(s):
        n = len(s)
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            dp[i] = dp[i - 1]
            for L in range(4, min(14, i + 1)):
                if s[i - L : i] in words4:
                    val = dp[i - L] + L
                    if val > dp[i]:
                        dp[i] = val
        return dp[n] / max(1, n)

    ho = load_tsv(args.heldout)
    ho_toks = [t for _, toks in ho for t in toks]
    real_s = "".join(decode_tok(t, kv) for t in ho_toks)
    real_lp = avg_lp(real_s)
    real_cov4 = cov4(real_s)

    rng = random.Random(args.seed)
    active_keys = sorted(k for k in set(ho_toks) if k in kv and kv[k] != "")
    active_vals = [kv[k] for k in active_keys]
    ctrl_lps = []
    ctrl_cov4s = []
    for _ in range(args.controls):
        pv = list(active_vals)
        rng.shuffle(pv)
        cm = dict(kv)
        for k, v in zip(active_keys, pv):
            cm[k] = v
        cs = "".join(decode_tok(t, cm) for t in ho_toks)
        ctrl_lps.append(avg_lp(cs))
        ctrl_cov4s.append(cov4(cs))

    n_c = len(ctrl_lps)
    mean_lp = sum(ctrl_lps) / n_c
    sd_lp = (sum((x - mean_lp) ** 2 for x in ctrl_lps) / n_c) ** 0.5
    mean_c = sum(ctrl_cov4s) / n_c
    sd_c = (sum((x - mean_c) ** 2 for x in ctrl_cov4s) / n_c) ** 0.5
    beat_lp = sum(1 for x in ctrl_lps if real_lp > x)
    beat_c = sum(1 for x in ctrl_cov4s if real_cov4 > x)

    print(f"\n=== FROZEN-KEY CONTROL TEST: f053-f055 ({len(ho_toks)} signs, {len(words)} lexicon words) ===")
    print(f"Decoded length      : {len(real_s)} chars | active non-null keys: {len(active_keys)}")
    print(
        f"4-gram avg logP/ch  : REAL={real_lp:.4f} vs CTRL mean={mean_lp:.4f} sd={sd_lp:.4f} "
        f"max={max(ctrl_lps):.4f} z={(real_lp - mean_lp) / sd_lp:+.2f} beats={beat_lp}/{n_c}"
    )
    print(
        f"Word>=4 coverage    : REAL={real_cov4:.4f} vs CTRL mean={mean_c:.4f} sd={sd_c:.4f} "
        f"max={max(ctrl_cov4s):.4f} z={(real_cov4 - mean_c) / sd_c:+.2f} beats={beat_c}/{n_c}"
    )
    print(
        f"Calibration (seure1558 gold, {len(seure_text)} ch): "
        f"avg_lp={avg_lp(seure_text):.4f}, cov4(first 2000)={cov4(seure_text[:2000]):.4f}"
    )


if __name__ == "__main__":
    main()
