#!/usr/bin/env python3
"""Standalone 200-shuffle statistical control suite for berzin1921 (M316-046-0258b).

Uses only files inside this folder (transcription.txt, key.json, dvp_ru4.u32.gz).
Run:
  python3 controls.py          # print summary and verify against controls.json if present
  python3 controls.py --check  # exit 1 if controls.json differs
  python3 controls.py --write  # regenerate controls.json
"""

import gzip
import json
import math
import random
import sys
from pathlib import Path
import numpy as np

from replay import ROOT, load_key, parse_transcription, sub10

ABC30 = "абвгдежзиклмнопрстуфхцчшщыьэюя"
CH2I = {c: i for i, c in enumerate(ABC30)}
SEED = 20261230
N_CTRL = 200
MISS_PENALTY = -10.0


def load_dvp_lm():
    """Load smoothed 1..4-gram natural-log probability tables from dvp_ru4.u32.gz
    (aggregate counts from Dokumenty vneshnei politiki SSSR, vols. II, III, V)."""
    raw = np.frombuffer(gzip.decompress((ROOT / "dvp_ru4.u32.gz").read_bytes()), dtype="<u4")
    h1 = raw[:30].astype(np.float64)
    p1 = (h1 + 50.0 / 30.0) / (h1.sum() + 50.0)
    logp1 = np.log(p1)

    start = 30
    p = p1
    h_prev = h1
    logp2 = None
    for j, weight in ((2, 50.0), (3, 25.0), (4, 12.0)):
        h = raw[start : start + 30**j].astype(np.float64)
        start += len(h)
        p = (h + weight * np.tile(p, 30)) / np.repeat(h_prev + weight, 30)
        if j == 2:
            logp2 = np.log(p)
        h_prev = h
    assert start == len(raw)
    logp4 = np.log(p)
    return logp1, logp2.reshape(30, 30), logp4


def score_indices_4gram(seq, logp4):
    """Mean natural-log 4-gram probability over intact runs; out-of-table (-2) penalized at MISS_PENALTY."""
    tot = 0.0
    n = 0
    misses = 0
    run = []
    for idx in list(seq) + [-1]:
        if idx == -2:
            misses += 1
            tot += MISS_PENALTY
            n += 1
            if len(run) >= 4:
                arr = np.array(run, dtype=np.int64)
                codes = ((arr[:-3] * 30 + arr[1:-2]) * 30 + arr[2:-1]) * 30 + arr[3:]
                tot += float(logp4[codes].sum())
                n += len(codes)
            run = []
        elif idx < 0:
            if len(run) >= 4:
                arr = np.array(run, dtype=np.int64)
                codes = ((arr[:-3] * 30 + arr[1:-2]) * 30 + arr[2:-1]) * 30 + arr[3:]
                tot += float(logp4[codes].sum())
                n += len(codes)
            run = []
        else:
            run.append(idx)
    return (tot / n if n > 0 else -15.0), misses


def slots_to_pairs(slots, pad_last=True):
    """Convert slot strings to [(channel, pair_int_or_None)] excluding odd-length pad."""
    out = []
    for slot, g in enumerate(slots):
        par = slot % 2
        for pi in range(2):
            if pad_last and slot == len(slots) - 1 and pi == 1:
                continue
            pr = g[pi * 2 : pi * 2 + 2]
            out.append((par * 2 + pi, int(pr) if pr.isdigit() else None))
    return out


def decode_pairs_fixed(pairs, keys_int, table_idx):
    seq = []
    for ch, val in pairs:
        if val is None:
            seq.append(-1)
            continue
        k = keys_int[ch]
        code = ((val // 10 - k // 10) % 10) * 10 + ((val % 10 - k % 10) % 10)
        seq.append(table_idx[code] if code < 29 else -2)
    return seq


def best_sub10_keys_4cycle(pairs, table_idx, logp1, logp2):
    """Exact global 4-cycle bigram DP over all 100^4 sub10 shift vectors (k0, k1, k2, k3).
    Because consecutive pairs follow channels 0->1->2->3->0, the sum of unigram + bigram
    log-probabilities decomposes around the 4-cycle and is maximized globally via 100x100 matrices."""
    # Build lookup map: code_map[k, val] -> letter index (0..29) or -2 for out-of-table
    vals = np.arange(100, dtype=np.int32)
    ks = np.arange(100, dtype=np.int32)[:, None]
    codes = ((vals[None, :] // 10 - ks // 10) % 10) * 10 + ((vals[None, :] % 10 - ks % 10) % 10)
    t_arr = np.array(list(table_idx) + [-2] * 71, dtype=np.int32)
    decoded_lut = t_arr[codes]  # (100, 100)

    # Channel unigram scores (100,)
    uni = np.zeros((4, 100), dtype=np.float64)
    for ch, val in pairs:
        if val is None:
            continue
        li = decoded_lut[:, val]
        uni[ch] += np.where(li >= 0, logp1[np.maximum(li, 0)], MISS_PENALTY)

    # Transition matrices W[e] of shape (100, 100) for channel edge e -> (e+1)%4
    W = [np.zeros((100, 100), dtype=np.float64) for _ in range(4)]
    for (c1, v1), (c2, v2) in zip(pairs, pairs[1:]):
        if v1 is None or v2 is None or (c1 + 1) % 4 != c2:
            continue
        l1 = decoded_lut[:, v1]  # (100,)
        l2 = decoded_lut[:, v2]  # (100,)
        ok = (l1[:, None] >= 0) & (l2[None, :] >= 0)
        sc = np.where(ok, logp2[np.maximum(l1[:, None], 0), np.maximum(l2[None, :], 0)], MISS_PENALTY)
        W[c1] += sc

    # Fold unigrams into edges: M01 = uni[0][:,None] + W[0] + uni[1][None,:], etc.
    M01 = uni[0][:, None] + W[0] + uni[1][None, :]
    M12 = W[1] + uni[2][None, :]
    M23 = W[2] + uni[3][None, :]
    M30 = W[3]

    # Exact max-plus product: P02[k0, k2] = max_{k1} (M01[k0, k1] + M12[k1, k2])
    #                         P20[k2, k0] = max_{k3} (M23[k2, k3] + M30[k3, k0])
    s012 = M01[:, :, None] + M12[None, :, :]
    arg1 = np.argmax(s012, axis=1)
    P02 = np.take_along_axis(s012, arg1[:, None, :], axis=1)[:, 0, :]

    s230 = M23[:, :, None] + M30[None, :, :]
    arg3 = np.argmax(s230, axis=1)
    P20 = np.take_along_axis(s230, arg3[:, None, :], axis=1)[:, 0, :]

    total = P02 + P20.T
    best_flat = int(np.argmax(total))
    k0, k2 = divmod(best_flat, 100)
    k1 = int(arg1[k0, k2])
    k3 = int(arg3[k2, k0])
    return [k0, k1, k2, k3]


def summarize(obs, arr):
    a = np.asarray(arr, dtype=np.float64)
    mu = float(a.mean())
    sd = float(a.std(ddof=1)) if len(a) > 1 else 0.0
    mx = float(a.max())
    ge = int((a >= obs - 1e-12).sum())
    z = (obs - mu) / sd if sd > 1e-12 else 0.0
    return {
        "n": len(arr),
        "observed": round(obs, 4),
        "null_mean": round(mu, 4),
        "null_sd": round(sd, 4),
        "null_max": round(mx, 4),
        "z": round(z, 2),
        "exceedances": ge,
        "p_empirical": round((ge + 1) / (len(arr) + 1), 6),
    }


def run_controls():
    key = load_key()
    _, _, slots = parse_transcription(key)
    logp1, logp2, logp4 = load_dvp_lm()

    table_idx = [CH2I[ch] for ch in key["table"]]
    keys_int = [int(x) for x in key["additive_pairs"]]

    # 1. sub10 vs carrying sub100 minimum possible out-of-range misses per channel
    pairs_full = slots_to_pairs(slots, pad_last=True)
    sub10_vs_sub100 = []
    for ch in range(4):
        ch_vals = [v for c, v in pairs_full if c == ch and v is not None]
        min10 = min(
            sum(1 for v in ch_vals if ((v // 10 - k // 10) % 10) * 10 + ((v % 10 - k % 10) % 10) >= 29)
            for k in range(100)
        )
        min100 = min(sum(1 for v in ch_vals if (v - k) % 100 >= 29) for k in range(100))
        sub10_vs_sub100.append({"channel": ch, "n_pairs": len(ch_vals), "min_misses_sub10": min10, "min_misses_sub100": min100})

    obs_seq = decode_pairs_fixed(pairs_full, keys_int, table_idx)
    obs_s4, obs_miss = score_indices_4gram(obs_seq, logp4)
    assert obs_miss == 0

    # Verify exact 4-cycle DP on pre-gap slots 00..54 alone recovers exact key [37, 59, 13, 91]
    pre_pairs = slots_to_pairs(slots[:55], pad_last=False)
    pre_dp_keys = best_sub10_keys_4cycle(pre_pairs, table_idx, logp1, logp2)
    assert pre_dp_keys == keys_int, f"pre-gap DP keys {pre_dp_keys} != {keys_int}"

    # Verify exact 4-cycle DP on full M1 recovers exact key [37, 59, 13, 91]
    full_dp_keys = best_sub10_keys_4cycle(pairs_full, table_idx, logp1, logp2)
    assert full_dp_keys == keys_int

    rng = random.Random(SEED)

    # Mark final slot with '*' so trailing odd-length pad 11 moves with slot 74 cleanly
    tagged_slots = slots[:-1] + [slots[-1] + "*"]

    def tagged_to_pairs(seq_slots):
        out = []
        for idx, g in enumerate(seq_slots):
            par = idx % 2
            n_p = 1 if g.endswith("*") else 2
            for pi in range(n_p):
                pr = g[pi * 2 : pi * 2 + 2]
                out.append((par * 2 + pi, int(pr) if pr.isdigit() else None))
        return out

    # Control A: 200 whole-group shuffles (fixed key AND matched-effort 100^4 DP shift refit)
    gshuf_fixed, gshuf_dp = [], []
    for _ in range(N_CTRL):
        sh = list(tagged_slots)
        rng.shuffle(sh)
        ps = tagged_to_pairs(sh)
        s_fix, _ = score_indices_4gram(decode_pairs_fixed(ps, keys_int, table_idx), logp4)
        gshuf_fixed.append(s_fix)
        k_opt = best_sub10_keys_4cycle(ps, table_idx, logp1, logp2)
        s_dp, _ = score_indices_4gram(decode_pairs_fixed(ps, k_opt, table_idx), logp4)
        gshuf_dp.append(s_dp)

    # Control B: 200 within-parity shuffles (preserves exact channel tens-row ranges and distributions)
    evens = [tagged_slots[i] for i in range(0, len(tagged_slots), 2)]
    odds = [tagged_slots[i] for i in range(1, len(tagged_slots), 2)]
    pshuf_fixed, pshuf_dp = [], []
    for _ in range(N_CTRL):
        ev, od = list(evens), list(odds)
        rng.shuffle(ev)
        rng.shuffle(od)
        merged = [ev[i // 2] if i % 2 == 0 else od[i // 2] for i in range(len(tagged_slots))]
        ps = tagged_to_pairs(merged)
        s_fix, _ = score_indices_4gram(decode_pairs_fixed(ps, keys_int, table_idx), logp4)
        pshuf_fixed.append(s_fix)
        k_opt = best_sub10_keys_4cycle(ps, table_idx, logp1, logp2)
        s_dp, _ = score_indices_4gram(decode_pairs_fixed(ps, k_opt, table_idx), logp4)
        pshuf_dp.append(s_dp)

    # Control C: 200 random 29-letter tables (fixed shifts AND matched-effort 100^4 DP shift refit)
    rand_fixed, rand_dp = [], []
    for _ in range(N_CTRL):
        rtab = list(table_idx)
        rng.shuffle(rtab)
        s_fix, _ = score_indices_4gram(decode_pairs_fixed(pairs_full, keys_int, rtab), logp4)
        rand_fixed.append(s_fix)
        k_opt = best_sub10_keys_4cycle(pairs_full, rtab, logp1, logp2)
        s_dp, _ = score_indices_4gram(decode_pairs_fixed(pairs_full, k_opt, rtab), logp4)
        rand_dp.append(s_dp)

    # Control D: Held-out post-gap tail (slots 57..74, 34 intact letters, 0 free parameters)
    post_tagged = tagged_slots[57:]
    def post_pairs(seq_slots):
        out = []
        for idx, g in enumerate(seq_slots):
            par = (57 + idx) % 2
            n_p = 1 if g.endswith("*") else 2
            for pi in range(n_p):
                pr = g[pi * 2 : pi * 2 + 2]
                out.append((par * 2 + pi, int(pr) if pr.isdigit() else None))
        return out

    obs_post_s4, obs_post_miss = score_indices_4gram(decode_pairs_fixed(post_pairs(post_tagged), pre_dp_keys, table_idx), logp4)
    assert obs_post_miss == 0
    post_odd = [post_tagged[i] for i in range(0, len(post_tagged), 2)]
    post_even = [post_tagged[i] for i in range(1, len(post_tagged), 2)]
    post_pshuf = []
    for _ in range(N_CTRL):
        o2, e2 = list(post_odd), list(post_even)
        rng.shuffle(o2)
        rng.shuffle(e2)
        merged = [o2[i // 2] if i % 2 == 0 else e2[i // 2] for i in range(len(post_tagged))]
        s_p, _ = score_indices_4gram(decode_pairs_fixed(post_pairs(merged), pre_dp_keys, table_idx), logp4)
        post_pshuf.append(s_p)

    return {
        "seed": SEED,
        "n_controls": N_CTRL,
        "model": "DVP SSSR vols. II, III, V (4-gram natural log-probability, dvp_ru4.u32.gz)",
        "observed_full_score4": round(obs_s4, 4),
        "observed_full_misses": obs_miss,
        "pre_gap_dp_recovered_keys": [f"{k:02d}" for k in pre_dp_keys],
        "full_dp_recovered_keys": [f"{k:02d}" for k in full_dp_keys],
        "sub10_vs_sub100_min_misses": sub10_vs_sub100,
        "fixed_key_whole_group_shuffles": summarize(obs_s4, gshuf_fixed),
        "refit_100e4_whole_group_shuffles": summarize(obs_s4, gshuf_dp),
        "fixed_key_within_parity_shuffles": summarize(obs_s4, pshuf_fixed),
        "refit_100e4_within_parity_shuffles": summarize(obs_s4, pshuf_dp),
        "fixed_shift_random_29_tables": summarize(obs_s4, rand_fixed),
        "refit_100e4_random_29_tables": summarize(obs_s4, rand_dp),
        "heldout_post_gap_within_parity_shuffles": summarize(obs_post_s4, post_pshuf),
    }


def main():
    res = run_controls()
    out_path = ROOT / "controls.json"
    if "--write" in sys.argv:
        out_path.write_bytes((json.dumps(res, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
        print("Wrote", out_path)
    elif out_path.is_file():
        saved = json.loads(out_path.read_text(encoding="utf-8"))
        if saved != res:
            print("CONTROLS MISMATCH against controls.json!", file=sys.stderr)
            sys.exit(1)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
