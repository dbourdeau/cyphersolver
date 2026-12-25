#!/usr/bin/env python3
"""5,000-trial statistical controls for lutovinov1921no553 (Catalogue #9043).

Uses cyphersolver/lang/lexicons/de.json.gz weighted by empirical word-occurrence
counts (with stops and open codes breaking 3-gram windows, matching
targets/swet1921_latin/controls.py) to run three 5,000-trial random permutation tests:

  1. 5,000-trial length-preserving substitution-table redeal control.
  2. 5,000-trial 25-column transposition permutation control.
  3. 5,000-trial 660-digit payload stream permutation control.
"""
import collections
import gzip
import json
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
ALPHA_LAT = "abcdefghijklmnopqrstuvwxyz"


def load_german_lexicon_3gram():
    de_path = os.path.join(REPO, "lang", "lexicons", "de.json.gz")
    with gzip.open(de_path, "rt", encoding="utf-8") as fh:
        de_lex = json.load(fh)
    c3 = collections.Counter()
    c2 = collections.Counter()
    tot_tokens = 0
    for word, cnt in de_lex.items():
        wl = "".join(ch for ch in word.lower() if ch in ALPHA_LAT)
        if len(wl) >= 3:
            tot_tokens += cnt
            for i in range(len(wl) - 2):
                c3[wl[i : i + 3]] += cnt
                c2[wl[i : i + 2]] += cnt
    return len(de_lex), tot_tokens, c3, c2


def score_windowed_3gram(pairs, kmap, c3, c2):
    segs = []
    cur = []
    for p in pairs:
        v = kmap.get(p, "?") if "?" not in p else "?"
        if v.isalpha():
            cur.append(v.lower())
        elif cur:
            segs.append("".join(cur))
            cur = []
    if cur:
        segs.append("".join(cur))
    tot = 0.0
    n_win = 0
    for s in segs:
        for i in range(len(s) - 2):
            tot += math.log((c3[s[i : i + 3]] + 1.0) / (c2[s[i : i + 2]] + 26.0))
            n_win += 1
    return tot / n_win if n_win > 0 else -10.0


def load_payload_and_key():
    with open(os.path.join(HERE, "key.json"), encoding="utf-8") as fh:
        meta = json.load(fh)
    groups = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if s and not s.startswith("#"):
                groups.extend(s.split())
    fr = meta["framing"]
    skip = {fr["opener_group_index"]} | set(fr["counter_group_indices"]) | set(fr["drop_duplicate_group_indices"])
    ins_counts = collections.Counter(fr.get("insert_masked_group_before_raw_indices", []))
    reps = fr.get("replace_raw_groups", {})
    body = []
    for idx, g in enumerate(groups):
        for _ in range(ins_counts[idx]):
            body.append("?????")
        if str(idx) in reps:
            g = reps[str(idx)]
        if idx in skip:
            continue
        body.append(re.sub(r"[^0-9]", "?", g).ljust(5, "?")[:5])
    early_set = set(fr["early_indicator_body_groups_zero_based"])
    d_idx = fr["early_indicator_digit_index"]
    late_set = set(fr["late_indicator_body_groups_zero_based"])
    chunks = []
    for i, g in enumerate(body):
        if i in early_set:
            chunks.append(g[:d_idx] + g[d_idx + 1 :])
        elif i in late_set:
            continue
        else:
            chunks.append(g)
    stream = "".join(chunks)
    if fr["terminal_zero_fill"] > 0:
        stream = stream[: -fr["terminal_zero_fill"]]

    key = {}
    with open(os.path.join(HERE, "key.tsv"), encoding="utf-8") as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if not parts or parts[0] == "pair":
                continue
            key[parts[0].strip()] = parts[1].strip()
    return stream, meta["width"], meta["wire_block_to_grid_col_zero_based"], key


def pairs_from_order(stream, w, order):
    n = len(stream)
    row = ["?"] * n
    pos = 0
    for col in order:
        for idx in range(col, n, w):
            row[idx] = stream[pos]
            pos += 1
    return [row[i] + row[i + 1] for i in range(0, n, 2)]


def summarize(real_val, samples, label):
    mu = sum(samples) / len(samples)
    sd = (sum((x - mu) ** 2 for x in samples) / len(samples)) ** 0.5
    z = (real_val - mu) / sd if sd > 0 else 0.0
    exc = sum(1 for x in samples if x >= real_val)
    print(
        f"{label}: real={real_val:.4f}, null_mean={mu:.4f} ± {sd:.4f}, "
        f"null_max={max(samples):.4f}, z={z:.2f}, exceedances={exc}/{len(samples)}"
    )
    if exc > 0 or z < 3.5:
        raise RuntimeError(f"Control failed threshold: {label} (z={z:.2f}, exc={exc})")
    return z, exc


def main():
    n_types, n_toks, c3, c2 = load_german_lexicon_3gram()
    stream, w, real_order, key = load_payload_and_key()
    assert len(stream) == 660 and w == 25

    real_pairs = pairs_from_order(stream, w, real_order)
    real_sc = score_windowed_3gram(real_pairs, key, c3, c2)

    print(
        f"lutovinov1921no553 control (lang/lexicons/de.json.gz frequency-weighted 3-gram: "
        f"{n_types} headwords, {n_toks} weighted occurrences)"
    )

    rng = random.Random(20261222 + 9043)
    len_bins = {1: [], 2: [], 3: []}
    for k, v in key.items():
        if v.isalpha() and len(v) in len_bins:
            len_bins[len(v)].append(k)

    redeal_null = []
    for _ in range(5000):
        m = dict(key)
        for _, ks in len_bins.items():
            vs = [key[x] for x in ks]
            rng.shuffle(vs)
            for k_code, v_str in zip(ks, vs):
                m[k_code] = v_str
        redeal_null.append(score_windowed_3gram(real_pairs, m, c3, c2))
    summarize(real_sc, redeal_null, "1. 5,000-trial length-preserving table-redeal control")

    col_null = []
    for _ in range(5000):
        perm = real_order[:]
        rng.shuffle(perm)
        if perm == real_order:
            continue
        ps = pairs_from_order(stream, w, perm)
        col_null.append(score_windowed_3gram(ps, key, c3, c2))
    summarize(real_sc, col_null, f"2. 5,000-trial {w}-column transposition control")

    dig_list = list(stream)
    dig_null = []
    for _ in range(5000):
        ds = dig_list[:]
        rng.shuffle(ds)
        ps = pairs_from_order("".join(ds), w, real_order)
        dig_null.append(score_windowed_3gram(ps, key, c3, c2))
    summarize(real_sc, dig_null, f"3. 5,000-trial {len(stream)}-digit stream permutation control")
    print("verdict: pass")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
