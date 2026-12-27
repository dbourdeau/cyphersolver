#!/usr/bin/env python3
"""Zero-leakage external statistical controls for swet1921no312 (Cat #12681 + #9101, Order 062, w=23).

Uses strictly frozen external assets from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}).
Runs:
  - Control 1a: 5,000 random width-23 column orders on raw NARA M316-042-0267 ciphertext
  - Control 1b: 5,000 digit-shuffled ciphertexts under Order 062
  - Control 2 : 20 search-matched SA refits (48 restarts x 25,000 steps + 2-opt polish) on shuffled CTs
"""
import gzip
import json
import os
import re
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_062 = np.array([1, 18, 19, 14, 5, 8, 12, 11, 22, 6, 16, 2, 9, 17, 0, 13, 20, 15, 7, 4, 10, 21, 3], dtype=np.int32)
W = 23

def find_swet_dir():
    here = Path(__file__).resolve().parent
    cands = [
        here.parent / "swet1921",
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921"),
    ]
    if len(sys.argv) > 1:
        cands.insert(0, Path(sys.argv[1]))
    for c in cands:
        if (c / "key.tsv").is_file() and (c / "dvp.u32.gz").is_file():
            return c
    raise FileNotFoundError("Could not locate frozen targets/swet1921 directory; pass path as argv[1].")

def build_full_tb(swet_dir):
    key_map, pair_counts = {}, {}
    for line in (swet_dir / "key.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 2 and len(p[0]) == 2 and p[0].isdigit():
            key_map[p[0]] = p[1]
            if len(p) >= 3 and p[2].isdigit():
                pair_counts[p[0]] = int(p[2])
    bi_counts = np.zeros((100, 100), dtype=float)
    for line in (swet_dir / "contacts.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        p = line.split("\t")
        if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
            bi_counts[int(p[0]), int(p[1])] = float(p[2])
    raw_lm = np.frombuffer(gzip.decompress((swet_dir / "dvp.u32.gz").read_bytes()), dtype="<u4")
    h, start = raw_lm[:30].astype(float), 30
    prob = [None, (h + 50 / 30) / (h.sum() + 50)]
    for j, weight in ((2, 50), (3, 25), (4, 12)):
        old = h
        h = raw_lm[start : start + 30**j].astype(float)
        prob.append((h + weight * np.tile(prob[-1], 30)) / np.repeat(old + weight, 30))
        start += len(h)
    counts = np.array([pair_counts.get(f"{i:02d}", 0) + 1.0 for i in range(100)], dtype=float)
    hh = counts.reshape(10, 10)
    digits = (hh.sum(0) + hh.sum(1)) / (2 * counts.sum())
    p = counts / counts.sum()
    base = np.log(p / np.outer(digits, digits).ravel())
    for i in range(100):
        if key_map.get(f"{i:02d}", "?") == "?":
            base[i] = min(base[i], -2.5)
    contact = np.log((bi_counts + 28 * p) / (bi_counts.sum(1, keepdims=True) + 28) / p)
    pairs = np.zeros((101, 101))
    pairs[:100, :100] = base + 0.66 * contact
    pairs[100, :100] = base

    def fold_word(v):
        if not v or v in ("?", ".", '"'):
            return ""
        out = ""
        for ch in v.lower():
            if ch == "ё": ch = "е"
            elif ch == "й": ch = "и"
            elif ch == "ъ": ch = "ь"
            if ch in ABC:
                out += ch
        return out

    letters = [fold_word(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array([sum(ABC.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts], dtype=np.int64)
    sizes = np.array(list(map(len, contexts)), dtype=np.int64)
    gain = np.zeros((101, 101, 101), dtype=float)
    for i, text in enumerate(letters[:100]):
        a2, size, value = prefixes.copy(), sizes.copy(), np.zeros(len(contexts))
        for ch in text:
            a2 = a2 * 30 + ABC.index(ch)
            for j in range(4):
                mask = size == j
                value[mask] += np.log(prob[j + 1][a2[mask]])
            a2, size = a2 % 27000, np.minimum(size + 1, 3)
        gain[:, :, i] = np.clip(value - value[-1], -4.0, 3.5).reshape(101, 101)
    return (0.72 * pairs[None, :, :] + 0.97 * gain).astype(np.float32)

@njit(cache=True)
def score_inv(ct, col_to_blk, tb):
    n = ct.shape[0]
    w = col_to_blk.shape[0]
    H = n // w
    rem = n % w
    blk_to_col = np.empty(w, dtype=np.int32)
    for col in range(w):
        blk_to_col[col_to_blk[col]] = col
    starts = np.empty(w, dtype=np.int32)
    pos = 0
    for b in range(w):
        starts[b] = pos
        pos += H + (1 if blk_to_col[b] < rem else 0)
    grid = np.empty(n, dtype=np.int32)
    for col in range(w):
        b = col_to_blk[col]
        st = starts[b]
        clen = H + (1 if col < rem else 0)
        idx = col
        for r in range(clen):
            grid[idx] = ct[st + r]
            idx += w
    a_prev = 100
    b_prev = 100
    tot = 0.0
    m = n // 2
    for i in range(m):
        d1 = grid[2 * i]
        d2 = grid[2 * i + 1]
        sg = 100 if (d1 < 0 or d2 < 0) else (d1 * 10 + d2)
        tot += tb[a_prev, b_prev, sg]
        a_prev = b_prev
        b_prev = sg
    return tot / m

@njit(parallel=True, cache=True)
def ctrl_1a(ct, w, tb, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 101)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        out[d] = score_inv(ct, p, tb)
    return out

@njit(parallel=True, cache=True)
def ctrl_1b(ct, col_to_blk, tb, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    n = ct.shape[0]
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 131)
        s = ct.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
        out[d] = score_inv(s, col_to_blk, tb)
    return out

@njit(parallel=True, cache=True)
def sa_one(ct, w, tb, n_restarts, n_steps, seed0):
    scores = np.empty(n_restarts, dtype=np.float64)
    for r in prange(n_restarts):
        np.random.seed(seed0 + r * 7919)
        cur = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            cur[i], cur[j] = cur[j], cur[i]
        cur_sc = score_inv(ct, cur, tb)
        b_sc = cur_sc
        b_p = cur.copy()
        t0, t1 = 0.25, 0.001
        for st in range(n_steps):
            T = t0 * ((t1 / t0) ** (st / n_steps))
            mv = np.random.randint(0, 6)
            cand = cur.copy()
            if mv == 0:
                i = np.random.randint(0, w); j = np.random.randint(0, w)
                cand[i], cand[j] = cand[j], cand[i]
            elif mv == 1:
                i = np.random.randint(0, w); j = np.random.randint(0, w)
                if i != j:
                    v = cand[i]
                    if i < j:
                        for k in range(i, j): cand[k] = cand[k + 1]
                    else:
                        for k in range(i, j, -1): cand[k] = cand[k - 1]
                    cand[j] = v
            elif mv == 2:
                L = np.random.randint(2, min(7, w - 1))
                i = np.random.randint(0, w - L + 1); j = np.random.randint(0, w - L + 1)
                if i != j:
                    tmp = cur[i:i + L].copy()
                    rem_arr = np.empty(w - L, dtype=np.int32)
                    t = 0
                    for k in range(w):
                        if k < i or k >= i + L:
                            rem_arr[t] = cur[k]; t += 1
                    for k in range(j): cand[k] = rem_arr[k]
                    for k in range(L): cand[j + k] = tmp[k]
                    for k in range(j, w - L): cand[k + L] = rem_arr[k]
            elif mv == 3:
                sh = np.random.randint(1, w)
                for k in range(w): cand[k] = cur[(k + sh) % w]
            elif mv == 4:
                i = np.random.randint(0, w - 1); j = np.random.randint(i + 1, min(w, i + 8))
                while i < j:
                    cand[i], cand[j] = cand[j], cand[i]; i += 1; j -= 1
            else:
                k = np.random.randint(0, w - 1)
                c1 = -1; c2 = -1
                for c in range(w):
                    if cand[c] == k: c1 = c
                    elif cand[c] == k + 1: c2 = c
                cand[c1] = k + 1; cand[c2] = k
            c_sc = score_inv(ct, cand, tb)
            diff = c_sc - cur_sc
            if diff >= 0.0 or np.random.random() < np.exp(diff / T):
                cur = cand; cur_sc = c_sc
                if cur_sc > b_sc:
                    b_sc = cur_sc; b_p = cur.copy()
        improved = True
        while improved:
            improved = False
            for i in range(w):
                for j in range(i + 1, w):
                    cand = b_p.copy()
                    cand[i], cand[j] = cand[j], cand[i]
                    sc = score_inv(ct, cand, tb)
                    if sc > b_sc + 1e-7:
                        b_sc = sc; b_p = cand; improved = True
        scores[r] = b_sc
    return float(np.max(scores))

def main():
    here = Path(__file__).resolve().parent
    swet_dir = find_swet_dir()
    tb = build_full_tb(swet_dir)
    # Raw NARA M316-042-0267 groups (verified directly on microfilm scan)
    txt = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = txt.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{5}", sec)
    body = [g for g in groups[1:] if g not in ("00025", "00050", "00075", "00100", "00125")]
    # Delete exact adjacent duplicate 26379 at body index 104 (group 109/110 on sheet; 26 groups in 00100..00125 block)
    assert body[103] == "26379" and body[104] == "26379", body[102:107]
    del body[104]
    chunks = [(g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(body) if i not in (len(body) - 3, len(body) - 2)]
    raw_digits = "".join(chunks)
    assert raw_digits.endswith("0000")
    payload = raw_digits[:-4]
    assert len(payload) == 606
    ct = np.array([int(c) for c in payload], dtype=np.int32)

    inv_062 = np.empty(W, dtype=np.int32)
    for b, c in enumerate(ORDER_062):
        inv_062[c] = b

    t0 = time.time()
    obs = float(score_inv(ct, inv_062, tb))
    print(f"Observed score (Order 062, w=23, raw NARA M316-042-0267 CT): {obs:+.6f}", flush=True)

    c1a = ctrl_1a(ct, W, tb, 5000, 202612271)
    c1b = ctrl_1b(ct, inv_062, tb, 5000, 202612272)
    print(f"Control 1a (5,000 random 23-col keys): mean={c1a.mean():+.4f} sd={c1a.std():.4f} max={c1a.max():+.4f} ge={int((c1a>=obs).sum())}/5000 z={(obs-c1a.mean())/c1a.std():+.2f}", flush=True)
    print(f"Control 1b (5,000 shuffled CTs)      : mean={c1b.mean():+.4f} sd={c1b.std():.4f} max={c1b.max():+.4f} ge={int((c1b>=obs).sum())}/5000 z={(obs-c1b.mean())/c1b.std():+.2f}", flush=True)

    rng = np.random.default_rng(202612273)
    c2 = []
    for k in range(20):
        sh = ct.copy()
        rng.shuffle(sh)
        c2.append(sa_one(sh, W, tb, 48, 25000, 400000 + k * 10000))
    c2 = np.array(c2)
    print(f"Control 2  (20 search-matched SA)    : mean={c2.mean():+.4f} sd={c2.std():.4f} max={c2.max():+.4f} ge={int((c2>=obs).sum())}/20 z={(obs-c2.mean())/c2.std():+.2f}", flush=True)
    print(f"Total control runtime: {time.time() - t0:.1f}s")

    res = {
        "catalogue_ids": [12681, 9101],
        "dispatch": "SWET 312 (28 April 1921, Viktor Kopp Berlin to Georgy Chicherin Moscow, relaying Louis Fraina)",
        "order_id": "062",
        "width": W,
        "payload_digits": 606,
        "dinomes": 303,
        "observed_score": obs,
        "unmapped_signs": 1,
        "control_1a_random_keys_5000": {
            "draws": 5000, "mean": float(c1a.mean()), "sd": float(c1a.std()), "max": float(c1a.max()),
            "ge": int((c1a >= obs).sum()), "z": float((obs - c1a.mean()) / c1a.std())
        },
        "control_1b_shuffled_ct_5000": {
            "draws": 5000, "mean": float(c1b.mean()), "sd": float(c1b.std()), "max": float(c1b.max()),
            "ge": int((c1b >= obs).sum()), "z": float((obs - c1b.mean()) / c1b.std())
        },
        "control_2_search_matched_sa_20": {
            "draws": 20, "restarts_per_draw": 48, "steps_per_restart": 25000,
            "mean": float(c2.mean()), "sd": float(c2.std()), "max": float(c2.max()),
            "ge": int((c2 >= obs).sum()), "z": float((obs - c2.mean()) / c2.std()),
            "scores": [float(x) for x in c2]
        }
    }
    (here / "control_results.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("Saved control_results.json")

if __name__ == "__main__":
    main()
