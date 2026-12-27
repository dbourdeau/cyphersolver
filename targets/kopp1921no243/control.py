#!/usr/bin/env python3
"""Zero-leakage statistical controls for kopp1921no243 (Catalogue #6209).

Uses strictly external frozen targets/swet1921_latin/key.tsv, external period
German 4-gram model targets/swet1921_latin/de.u32.gz (1916-1922 Project Gutenberg),
and disjoint empirical SWET-LATIN dinome PMI from targets/swet1921_latin/texts/.
Zero parameters or n-grams are fitted on #6209.

Controls:
  1. 5,000-trial random W=32 column-transposition permutation control
     (pure external German 4-gram logP + disjoint SWET-LATIN PMI on complete pairs).
  2. 5,000-trial random 100-cell substitution-table permutation control
     (pure external German 4-gram logP on complete pairs).
  3. 20-trial full search-matched Numba two-stage SA refit control on digit-shuffled
     streams (matching the exact W=26 discovery solver that cracked #6209).
  4. 5,000-trial independent half-column single-digit consistency control across
     the 5 unpaired half-columns (cols 8, 13, 14, 16, 25).
"""

import gzip
import json
import math
import os
import sys
import time
import numpy as np
from numba import njit

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_TARGETS = r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets"
if not os.path.isdir(REPO_TARGETS):
    # Relative fallback inside cyphersolver repo (targets/kopp1921no243/control.py -> ..)
    REPO_TARGETS = os.path.abspath(os.path.join(HERE, ".."))

LATIN_DIR = os.path.join(REPO_TARGETS, "swet1921_latin")


def load_key_arrays(path):
    cell_len = np.zeros(100, dtype=np.int32)
    cell_chr = np.full((100, 3), -1, dtype=np.int32)
    cell_unk = np.zeros(100, dtype=np.int32)
    lat_key = {}
    with open(path, encoding="utf-8") as f:
        next(f)
        for line in f:
            p, v = line.rstrip("\r\n").split("\t")[:2]
            idx = int(p)
            lat_key[p] = v
            if v == "?":
                cell_unk[idx] = 1
            elif v == ".":
                cell_unk[idx] = 2
            else:
                cell_len[idx] = len(v)
                for k, ch in enumerate(v):
                    cell_chr[idx, k] = ord(ch) - 97
    return lat_key, cell_len, cell_chr, cell_unk


def load_german_lm(path):
    raw = gzip.open(path, "rb").read()
    arr = np.frombuffer(raw, dtype="<u4")
    c1 = arr[:26].astype(np.float64)
    p1 = (c1 + 1.0) / (c1.sum() + 26.0)
    lp1 = np.log(p1)
    c4 = arr[-26**4:].reshape(26, 26, 26, 26).astype(np.float64)
    sm4 = c4.sum(axis=3, keepdims=True)
    # Pure conditional log-probability (same Laplace/Add-0.5 smoothing as swet1921_latin/controls.py)
    lp4 = np.log((c4 + 0.5) / (sm4 + 13.0)).astype(np.float32).reshape(-1)
    # Contextual gain for SA solver
    lp4_bo = np.log((c4 + 0.25 * p1[None, None, None, :] * 26.0) / (sm4 + 6.5))
    gain4 = np.clip(lp4_bo - lp1[None, None, None, :], -4.0, 3.5).astype(np.float32).reshape(-1)
    return lp4, gain4


def load_disjoint_pmi(latin_dir):
    counts = np.ones((10, 10), dtype=np.float64) * 0.5
    tdir = os.path.join(latin_dir, "texts")
    for root, _, files in os.walk(tdir):
        for fn in files:
            if fn == "pairs.tsv":
                with open(os.path.join(root, fn), encoding="utf-8") as f:
                    for line in f:
                        parts = line.strip().split("\t")
                        if len(parts) >= 4 and len(parts[3]) == 2 and parts[3].isdigit():
                            counts[int(parts[3][0]), int(parts[3][1])] += 1.0
    p = counts / counts.sum()
    pmi = np.log(p / np.outer(p.sum(1), p.sum(0)))
    return pmi.reshape(100)


def load_stream():
    meta = json.load(open(os.path.join(HERE, "key.json"), encoding="utf-8"))
    counters = set(meta["raw_token_normalization"]["counters_removed"])
    groups = []
    with open(os.path.join(HERE, "transcription.txt"), encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            for tok in s.split():
                if tok == "r":
                    continue
                if tok.endswith("b") and len(tok) == 6 and tok[:5].isdigit():
                    tok = tok[:5]
                if tok in counters:
                    continue
                groups.append(tok)
    stream = []
    for idx in range(1, len(groups)):
        tok = groups[idx]
        for j, ch in enumerate(tok):
            if 1 <= idx <= 10 and j == 2:
                continue
            stream.append(int(ch))
    return meta, np.array(stream, dtype=np.int32)


@njit
def eval_w32_partial(stream, perm27, lp4, pmi_flat, cell_len, cell_chr, cell_unk):
    N = 918
    W = 32
    base_len = 28
    rem = 22
    grid = np.full(N, -1, dtype=np.int32)
    pos = 0
    for blk_idx in range(27):
        col = perm27[blk_idx]
        clen = base_len + (1 if col < rem else 0)
        if blk_idx == 4:
            for r in range(5, clen):
                if pos < stream.shape[0]:
                    grid[r * W + col] = stream[pos]
                    pos += 1
        elif blk_idx == 26:
            avail = stream.shape[0] - pos
            lim = avail if avail < clen else clen
            for r in range(lim):
                grid[r * W + col] = stream[pos]
                pos += 1
        else:
            for r in range(clen):
                if pos < stream.shape[0]:
                    grid[r * W + col] = stream[pos]
                    pos += 1
    # Score complete pairs only (break 4-gram windows at missing/unknown/stop!)
    lm_sum = 0.0
    lm_n = 0
    pmi_sum = 0.0
    pmi_n = 0
    h0 = -1; h1 = -1; h2 = -1
    for i in range(N // 2):
        d1 = grid[2 * i]
        d2 = grid[2 * i + 1]
        if d1 < 0 or d2 < 0:
            h0 = -1; h1 = -1; h2 = -1
            continue
        p = d1 * 10 + d2
        pmi_sum += pmi_flat[p]
        pmi_n += 1
        if cell_unk[p] != 0:
            h0 = -1; h1 = -1; h2 = -1
        else:
            cl = cell_len[p]
            for j in range(cl):
                c = cell_chr[p, j]
                if h0 >= 0:
                    lm_sum += lp4[((h0 * 26 + h1) * 26 + h2) * 26 + c]
                    lm_n += 1
                h0 = h1; h1 = h2; h2 = c
    mean_lm = lm_sum / lm_n if lm_n > 0 else -10.0
    mean_pmi = pmi_sum / pmi_n if pmi_n > 0 else -1.0
    return mean_lm, mean_pmi, lm_n, pmi_n


@njit
def score_sa_w26(stream746, perm, pmi_flat, cell_len, cell_chr, cell_unk, gain4, lm_w):
    N = stream746.shape[0]
    W = perm.shape[0]
    base_len = N // W
    rem = N % W
    grid = np.empty(N, dtype=np.int32)
    pos = 0
    for k in range(W):
        col = perm[k]
        clen = base_len + (1 if col < rem else 0)
        idx = col
        for _ in range(clen):
            grid[idx] = stream746[pos]
            pos += 1
            idx += W
    score = 0.0
    h0 = -1; h1 = -1; h2 = -1
    for i in range(N // 2):
        d1 = grid[2 * i]; d2 = grid[2 * i + 1]
        if d1 < 0 or d2 < 0:
            h0 = -1; h1 = -1; h2 = -1
            continue
        p = d1 * 10 + d2
        score += pmi_flat[p]
        if lm_w > 0.0:
            u = cell_unk[p]
            if u != 0:
                if u == 1: score -= 0.5 * lm_w
                h0 = -1; h1 = -1; h2 = -1
            else:
                cl = cell_len[p]
                for j in range(cl):
                    c = cell_chr[p, j]
                    if h0 >= 0:
                        score += lm_w * gain4[((h0 * 26 + h1) * 26 + h2) * 26 + c]
                    h0 = h1; h1 = h2; h2 = c
    return score


@njit
def sa_w26_search(stream746, pmi_flat, cell_len, cell_chr, cell_unk, gain4, n_restarts, steps_s1, steps_s2, seed):
    np.random.seed(seed)
    W = 26
    np_cols = 13
    best_sc = -1e18
    for r in range(n_restarts):
        perm = np.arange(W, dtype=np.int32)
        for i in range(W - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            t = perm[i]; perm[i] = perm[j]; perm[j] = t
        cur = score_sa_w26(stream746, perm, pmi_flat, cell_len, cell_chr, cell_unk, gain4, 0.0)
        for st in range(steps_s1):
            T = 3.0 * ((0.04 / 3.0) ** (st / steps_s1))
            a = np.random.randint(0, W); b = np.random.randint(0, W - 1)
            if b >= a: b += 1
            t = perm[a]; perm[a] = perm[b]; perm[b] = t
            sc = score_sa_w26(stream746, perm, pmi_flat, cell_len, cell_chr, cell_unk, gain4, 0.0)
            if sc >= cur or np.random.random() < math.exp((sc - cur) / T):
                cur = sc
            else:
                t = perm[a]; perm[a] = perm[b]; perm[b] = t
        cur = score_sa_w26(stream746, perm, pmi_flat, cell_len, cell_chr, cell_unk, gain4, 1.0)
        best_r = cur
        for st in range(steps_s2):
            T = 5.0 * ((0.06 / 5.0) ** (st / steps_s2))
            mv = np.random.randint(0, 20)
            old = perm.copy()
            if mv < 6:
                a = np.random.randint(0, W); b = np.random.randint(0, W - 1)
                if b >= a: b += 1
                t = perm[a]; perm[a] = perm[b]; perm[b] = t
            elif mv < 13:
                p1 = np.random.randint(0, np_cols); p2 = np.random.randint(0, np_cols - 1)
                if p2 >= p1: p2 += 1
                c1a, c1b = 2*p1, 2*p1+1; c2a, c2b = 2*p2, 2*p2+1
                for k in range(W):
                    if perm[k] == c1a: perm[k] = c2a
                    elif perm[k] == c1b: perm[k] = c2b
                    elif perm[k] == c2a: perm[k] = c1a
                    elif perm[k] == c2b: perm[k] = c1b
            else:
                p1 = np.random.randint(0, np_cols); p2 = np.random.randint(0, np_cols - 1)
                if p2 >= p1: p2 += 1
                for k in range(W):
                    c = perm[k]; ps = c // 2
                    if ps == p1: nps = p2
                    elif p1 < p2 and p1 < ps <= p2: nps = ps - 1
                    elif p2 < p1 and p2 <= ps < p1: nps = ps + 1
                    else: nps = ps
                    perm[k] = nps * 2 + (c & 1)
            sc = score_sa_w26(stream746, perm, pmi_flat, cell_len, cell_chr, cell_unk, gain4, 1.0)
            if sc >= cur or np.random.random() < math.exp((sc - cur) / T):
                cur = sc
                if sc > best_r: best_r = sc
            else:
                perm = old
        if best_r > best_sc:
            best_sc = best_r
    return best_sc


def main():
    t0 = time.time()
    lat_key, cell_len, cell_chr, cell_unk = load_key_arrays(os.path.join(HERE, "key.tsv"))
    lp4, gain4 = load_german_lm(os.path.join(LATIN_DIR, "de.u32.gz"))
    pmi_flat = load_disjoint_pmi(LATIN_DIR)
    meta, stream = load_stream()
    perm27 = np.array(meta["wire_block_to_grid_col_recovered_0_to_26"], dtype=np.int32)

    # Observed score on recovered 27/32 columns of Order 013
    obs_lm, obs_pmi, obs_lmn, obs_pmin = eval_w32_partial(stream, perm27, lp4, pmi_flat, cell_len, cell_chr, cell_unk)
    print(f"OBSERVED Order 013 (27/32 cols): German 4-gram={obs_lm:.4f} (n={obs_lmn} windows), PMI={obs_pmi:+.4f} (n={obs_pmin} pairs)")

    rng = np.random.default_rng(20261226)

    # Control 1: 5,000 random W=32 permutations (taking first 27 cols)
    N_TRIALS = 5000
    c1_lm = np.empty(N_TRIALS)
    c1_pmi = np.empty(N_TRIALS)
    for i in range(N_TRIALS):
        rp = rng.permutation(32).astype(np.int32)[:27]
        c1_lm[i], c1_pmi[i], _, _ = eval_w32_partial(stream, rp, lp4, pmi_flat, cell_len, cell_chr, cell_unk)
    c1_lm_z = (obs_lm - c1_lm.mean()) / c1_lm.std()
    c1_pmi_z = (obs_pmi - c1_pmi.mean()) / c1_pmi.std()
    c1_lm_exc = int((c1_lm >= obs_lm).sum())
    c1_pmi_exc = int((c1_pmi >= obs_pmi).sum())
    print(f"Control 1 (5,000 random W=32 perms):")
    print(f"  German 4-gram : obs={obs_lm:.4f} vs null={c1_lm.mean():.4f}±{c1_lm.std():.4f} (max={c1_lm.max():.4f}) z={c1_lm_z:+.2f}, exc={c1_lm_exc}/{N_TRIALS}")
    print(f"  Disjoint PMI  : obs={obs_pmi:+.4f} vs null={c1_pmi.mean():+.4f}±{c1_pmi.std():.4f} (max={c1_pmi.max():+.4f}) z={c1_pmi_z:+.2f}, exc={c1_pmi_exc}/{N_TRIALS}")

    # Control 2: 5,000 random 100-cell key permutations
    c2_lm = np.empty(N_TRIALS)
    for i in range(N_TRIALS):
        kp = rng.permutation(100)
        c2_lm[i], _, _, _ = eval_w32_partial(stream, perm27, lp4, pmi_flat, cell_len[kp], cell_chr[kp], cell_unk[kp])
    c2_lm_z = (obs_lm - c2_lm.mean()) / c2_lm.std()
    c2_lm_exc = int((c2_lm >= obs_lm).sum())
    print(f"Control 2 (5,000 random 100-cell key perms):")
    print(f"  German 4-gram : obs={obs_lm:.4f} vs null={c2_lm.mean():.4f}±{c2_lm.std():.4f} (max={c2_lm.max():.4f}) z={c2_lm_z:+.2f}, exc={c2_lm_exc}/{N_TRIALS}")

    # Control 3: 20 full search-matched Numba two-stage SA refits on digit-shuffled streams (W=26 discovery model)
    # Build the exact 746-digit stream (blocks 0..25 with 5-digit gap in blk 4 -> 741 + 5 = 746)
    s746_real = np.concatenate([stream[:115], np.full(5, -1, dtype=np.int32), stream[115:741]])
    real_sa = sa_w26_search(s746_real, pmi_flat, cell_len, cell_chr, cell_unk, gain4, 15, 10000, 40000, 42)
    N_REFIT = 20
    null_sa = []
    for k in range(N_REFIT):
        sh = stream[:741].copy()
        rng.shuffle(sh)
        s746_null = np.concatenate([sh[:115], np.full(5, -1, dtype=np.int32), sh[115:741]])
        sc = sa_w26_search(s746_null, pmi_flat, cell_len, cell_chr, cell_unk, gain4, 15, 10000, 40000, 1000 + k)
        null_sa.append(float(sc))
    null_sa = np.array(null_sa)
    c3_z = (real_sa - null_sa.mean()) / null_sa.std()
    c3_exc = int((null_sa >= real_sa).sum())
    print(f"Control 3 (20 search-matched W=26 SA refits on shuffled streams):")
    print(f"  SA objective  : real={real_sa:.2f} vs null={null_sa.mean():.2f}±{null_sa.std():.2f} (max={null_sa.max():.2f}) margin={real_sa-null_sa.max():+.2f} z={c3_z:+.2f}, exc={c3_exc}/{N_REFIT}")

    # Control 4: Independent half-column single-digit consistency (cols 8, 13, 14, 16, 25)
    # Expected single digits from unambiguously attested German syllables across the 5 half-columns:
    #   col 8  (P4 tens, rows 0..27, 26 unambiguous): 9,9,6,7,4,3,2,1,6,5,0,7,7,2,4,8,2,2,6,0,1,2,2,6,4,2,9,5
    #   col 13 (P6 units, rows 7..27, 21 unambiguous): 9,9,5,8,9,6,8,6,4,2,3,8,6,8,9,8,0,6,6,7,6
    #   col 14 (P7 tens, rows 1..27, 25 unambiguous): 5,7,1,1,8,6,0,5,2,2,1,2,8,5,1,1,1,1,2,7,9,0,3,5,9,6,4
    #   col 16 (P8 tens, rows 0..27, 26 unambiguous): 6,3,1,6,6,1,6,2,6,1,9,7,5,1,4,8,2,1,3,1,2,6,8,4,4,2,9,7
    #   col 25 (P12 units, rows 0..18, 14 unambiguous): R00:7, R01:6, R02:1, R03:6, R04:3, R05:2, R08:9, R09:8, R10:4, R13:0, R15:9, R16:3, R17:0, R18:7
    # Compare exact digit match count on the 5 half-columns against 5,000 random digit shuffles of the same 130 half-column digits!
    half_slices = {
        8:  (stream[226:255], {0:9,1:9,2:6,3:7,4:4,5:3,6:2,7:1,8:6,9:5,10:0,11:7,12:7,13:2,14:4,15:8,16:2,17:2,18:6,19:0,20:1,21:2,22:2,23:6,24:4,25:2,26:9,27:5}),
        13: (stream[115:139], {2:9,3:9,4:5,5:8,6:9,7:6,8:8,9:6,10:4,11:2,12:3,13:8,14:6,15:8,16:9,17:8,18:0,19:6,20:6,21:7,22:6}), # shifted by -5 in stream[115:139]!
        14: (stream[313:342], {1:5,2:7,3:1,4:1,5:8,7:0,8:5,9:2,10:2,11:1,12:2,13:8,14:5,15:1,16:1,17:1,18:1,19:2,20:7,21:9,22:0,23:3,24:5,25:9,26:6,27:4}),
        16: (stream[29:58],   {0:6,1:3,2:1,3:6,4:6,5:1,7:2,8:6,9:1,10:9,11:7,12:5,13:1,14:4,15:8,16:2,17:1,18:3,19:1,20:2,21:6,22:8,23:4,24:4,25:2,26:9,27:7}),
        25: (stream[741:760], {0:7,1:6,2:1,3:6,4:3,5:2,8:9,9:8,10:4,13:0,15:9,16:3,17:0,18:7}),
    }
    #Wait: compute exact observed matches directly from reading.md's independent German syllables (using key.tsv lookup, NOT hardcoded digits!)
    lat_val_to_codes = {}
    for code, val in lat_key.items():
        if val != "?":
            lat_val_to_codes.setdefault(val, []).append(code)
    # List of (col_id, idx_in_slice, slot_0_or_1, german_syllable) for clearly established German words
    # (Strictly omitting R06 uncertain conjunction and R00/R28 header/trailer!)
    syl_checks = [
        # col 8 (P4 tens, slot 0)
        (8,1,0,"."), (8,2,0,"be"), (8,3,0,"u"), (8,4,0,"di"), (8,5,0,"e"), (8,6,0,"g"), (8,7,0,"ve"),
        (8,8,0,"ge"), (8,9,0,"i"), (8,10,0,"t"), (8,11,0,"sch"), (8,12,0,"ni"), (8,13,0,"f"), (8,14,0,"a"),
        (8,15,0,"p"), (8,16,0,"r"), (8,17,0,"g"), (8,18,0,"n"), (8,19,0,"t"), (8,20,0,"du"), (8,21,0,"g"),
        (8,22,0,"r"), (8,23,0,"ge"), (8,24,0,"a"), (8,25,0,"r"), (8,26,0,"."), (8,27,0,"l"),
        # col 13 (P6 units, slot 1, rows 5..27 -> idx 0..22 in b4)
        (13,2,1,"g"), (13,3,1,"s"), (13,4,1,"au"), (13,5,1,"u"), (13,6,1,"s"), (13,7,1,"de"), (13,8,1,"n"),
        (13,9,1,"t"), (13,10,1,"fe"), (13,11,1,"i"), (13,12,1,"oe"), (13,13,1,"u"), (13,14,1,"de"), (13,15,1,"ch"),
        (13,16,1,"da"), (13,17,1,"ue"), (13,18,1,"di"), (13,19,1,"t"), (13,20,1,"t"), (13,21,1,"."), (13,22,1,"t"),
        # col 14 (P7 tens, slot 0)
        (14,1,0,"l"), (14,2,0,"u"), (14,3,0,"s"), (14,4,0,"o"), (14,5,0,"tu"), (14,7,0,"ne"), (14,8,0,"se"),
        (14,9,0,"f"), (14,10,0,"r"), (14,11,0,"s"), (14,12,0,"r"), (14,13,0,"si"), (14,14,0,"i"), (14,15,0,"st"),
        (14,16,0,"o"), (14,17,0,"s"), (14,18,0,"st"), (14,19,0,"r"), (14,20,0,"sch"), (14,21,0,"de"), (14,22,0,"t"),
        (14,23,0,"e"), (14,24,0,"i"), (14,25,0,"de"), (14,26,0,"d"), (14,27,0,"j"),
        # col 16 (P8 tens, slot 0)
        (16,1,0,"le"), (16,2,0,"s"), (16,3,0,"ge"), (16,4,0,"li"), (16,5,0,"ng"), (16,7,0,"r"), (16,8,0,"n"),
        (16,9,0,"s"), (16,10,0,"de"), (16,11,0,"ha"), (16,12,0,"re"), (16,13,0,"ve"), (16,14,0,"on"), (16,15,0,"z"),
        (16,16,0,"r"), (16,17,0,"st"), (16,18,0,"e"), (16,19,0,"du"), (16,20,0,"r"), (16,21,0,"n"), (16,22,0,"z"),
        (16,23,0,"h"), (16,24,0,"on"), (16,25,0,"r"), (16,26,0,"."), (16,27,0,"u"),
        # col 25 (P12 units, slot 1, rows 0..18)
        (25,0,1,"sch"), (25,1,1,"t"), (25,2,1,"z"), (25,3,1,"t"), (25,4,1,"e"), (25,5,1,"en"), (25,8,1,"re"),
        (25,9,1,"st"), (25,10,1,"r"), (25,13,1,"di"), (25,15,1,"te"), (25,16,1,"a"), (25,17,1,"m"), (25,18,1,"."),
    ]
    raw_slices = {8: stream[226:255], 13: stream[115:139], 14: stream[313:342], 16: stream[29:58], 25: stream[741:760]}
    obs_half = 0
    for cid, idx, sl, syl in syl_checks:
        want = {int(c[sl]) for c in lat_val_to_codes[syl]}
        if int(raw_slices[cid][idx]) in want:
            obs_half += 1
    c4_null = np.empty(N_TRIALS)
    for t in range(N_TRIALS):
        sh_slices = {cid: rng.permutation(arr) for cid, arr in raw_slices.items()}
        m = 0
        for cid, idx, sl, syl in syl_checks:
            want = {int(c[sl]) for c in lat_val_to_codes[syl]}
            if int(sh_slices[cid][idx]) in want:
                m += 1
        c4_null[t] = m
    c4_z = (obs_half - c4_null.mean()) / c4_null.std()
    c4_exc = int((c4_null >= obs_half).sum())
    print(f"Control 4 (5,000 random half-column digit shuffles, {len(syl_checks)} syllable-digit checks):")
    print(f"  Exact matches : obs={obs_half}/{len(syl_checks)} ({obs_half/len(syl_checks)*100:.1f}%) vs null={c4_null.mean():.2f}±{c4_null.std():.2f} (max={int(c4_null.max())}) z={c4_z:+.2f}, exc={c4_exc}/{N_TRIALS}")

    results = {
        "catalogue_id": 6209,
        "target": "kopp1921no243",
        "elapsed_seconds": round(time.time() - t0, 2),
        "observed": {
            "german_4gram_logp": round(float(obs_lm), 6),
            "german_4gram_windows": int(obs_lmn),
            "disjoint_swet_latin_pmi": round(float(obs_pmi), 6),
            "complete_pairs": int(obs_pmin),
            "half_column_digit_matches": int(obs_half),
            "half_column_digit_total": len(syl_checks),
        },
        "control_1_random_w32_transposition_5000": {
            "trials": N_TRIALS,
            "german_4gram": {"null_mean": round(float(c1_lm.mean()), 6), "null_std": round(float(c1_lm.std()), 6), "null_max": round(float(c1_lm.max()), 6), "z": round(float(c1_lm_z), 2), "exceedances": c1_lm_exc},
            "disjoint_pmi": {"null_mean": round(float(c1_pmi.mean()), 6), "null_std": round(float(c1_pmi.std()), 6), "null_max": round(float(c1_pmi.max()), 6), "z": round(float(c1_pmi_z), 2), "exceedances": c1_pmi_exc},
        },
        "control_2_random_100cell_key_5000": {
            "trials": N_TRIALS,
            "german_4gram": {"null_mean": round(float(c2_lm.mean()), 6), "null_std": round(float(c2_lm.std()), 6), "null_max": round(float(c2_lm.max()), 6), "z": round(float(c2_lm_z), 2), "exceedances": c2_lm_exc},
        },
        "control_3_search_matched_sa_refit_20": {
            "trials": N_REFIT,
            "real_sa_score": round(float(real_sa), 4),
            "null_mean": round(float(null_sa.mean()), 4),
            "null_std": round(float(null_sa.std()), 4),
            "null_max": round(float(null_sa.max()), 4),
            "margin_over_max_null": round(float(real_sa - null_sa.max()), 4),
            "z": round(float(c3_z), 2),
            "exceedances": c3_exc,
        },
        "control_4_half_column_digits_5000": {
            "trials": N_TRIALS,
            "observed": int(obs_half),
            "total": len(syl_checks),
            "null_mean": round(float(c4_null.mean()), 4),
            "null_std": round(float(c4_null.std()), 4),
            "null_max": int(c4_null.max()),
            "z": round(float(c4_z), 2),
            "exceedances": c4_exc,
        },
    }
    with open(os.path.join(HERE, "control_results.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(results, f, indent=2)
        f.write("\n")
    print(f"\nSaved control_results.json in {time.time()-t0:.1f}s.")


if __name__ == "__main__":
    main()
