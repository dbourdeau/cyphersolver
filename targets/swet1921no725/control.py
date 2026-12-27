#!/usr/bin/env python3
"""Zero-leakage external statistical controls for swet1921no725 (Cat #12697 + #9187, Order 028, w=29).

Uses strictly frozen external assets from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}).
Runs:
  - Control 1a: 5,000 random width-29 column orders on raw NARA M316-044-0498 ciphertext (#12697)
  - Control 1b: 5,000 digit-shuffled ciphertexts under Order 028 (#12697)
  - Control 2 : 20 search-matched SA refits (48 restarts x 25,000 steps + 2-opt polish) on shuffled CTs
  - Tail check: Order 028 (..., 2, 5) vs brodowski1921no582 variant (..., 5, 2) on #12697
  - Blind cross-checks on companion CAW-WBH wire #9173 (Nr. 593, 1 July 1921, L=898) and
    sibling Polish witness #9187 (Nr. 725, 2 August 1921, L=356) when transcripts are available.
"""
import gzip
import json
import re
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_028 = np.array([
    12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13,
    16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 2, 5,
], dtype=np.int32)
ORDER_028_52 = np.array([
    12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13,
    16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 5, 2,
], dtype=np.int32)
W = 29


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
    return (0.72 * pairs[None, :, :] + 0.97 * gain).astype(np.float32), key_map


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
        if d1 < 0 or d2 < 0:
            a_prev = 100
            b_prev = 100
            continue
        sg = d1 * 10 + d2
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


def invert_order(b2c):
    inv = np.empty(len(b2c), dtype=np.int32)
    for b, c in enumerate(b2c):
        inv[c] = b
    return inv


def main():
    here = Path(__file__).resolve().parent
    swet_dir = find_swet_dir()
    tb, key_map = build_full_tb(swet_dir)

    txt = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = txt.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{5}", sec)
    body = [g for g in groups[1:] if g not in ("00025", "00050", "00075")]
    chunks = [(g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(body) if i not in (len(body) - 3, len(body) - 2)]
    raw_digits = "".join(chunks)
    assert raw_digits.endswith("0000")
    payload = raw_digits[:-4]
    assert len(payload) == 356
    ct = np.array([int(c) for c in payload], dtype=np.int32)

    inv_028 = invert_order(ORDER_028)
    inv_028_52 = invert_order(ORDER_028_52)

    t0 = time.time()
    obs = float(score_inv(ct, inv_028, tb))
    obs_52 = float(score_inv(ct, inv_028_52, tb))
    print(f"Observed score #12697 (Order 028 [...,2,5], w=29): {obs:+.6f}", flush=True)
    print(f"Swapped-tail   #12697 (brodowski1921no582 [...,5,2]): {obs_52:+.6f}", flush=True)

    c1a = ctrl_1a(ct, W, tb, 5000, 202612271)
    c1b = ctrl_1b(ct, inv_028, tb, 5000, 202612272)
    print(f"Control 1a (5,000 random 29-col keys): mean={c1a.mean():+.4f} sd={c1a.std():.4f} max={c1a.max():+.4f} ge={int((c1a>=obs).sum())}/5000 z={(obs-c1a.mean())/c1a.std():+.2f}", flush=True)
    print(f"Control 1b (5,000 shuffled CTs)      : mean={c1b.mean():+.4f} sd={c1b.std():.4f} max={c1b.max():+.4f} ge={int((c1b>=obs).sum())}/5000 z={(obs-c1b.mean())/c1b.std():+.2f}", flush=True)

    rng = np.random.default_rng(202612273)
    c2 = []
    for k in range(20):
        sh = ct.copy()
        rng.shuffle(sh)
        c2.append(sa_one(sh, W, tb, 48, 25000, 500000 + k * 10000))
    c2 = np.array(c2)
    print(f"Control 2  (20 search-matched SA)    : mean={c2.mean():+.4f} sd={c2.std():.4f} max={c2.max():+.4f} ge={int((c2>=obs).sum())}/20 z={(obs-c2.mean())/c2.std():+.2f}", flush=True)

    # Blind cross-checks on companion #9173 and sibling witness #9187 if hunt directory is present
    cross = {}
    hunt_dir = here.parent / "hunt_660_2_and_nara_ww1"
    f9173 = hunt_dir / "tr_9173.txt"
    if f9173.is_file():
        t73 = f9173.read_text(encoding="utf-8")
        tok73 = " ".join(ln.split(":", 1)[1].strip() for ln in t73.splitlines() if re.match(r"^L\d+:", ln)).split()
        cl73 = [g for g in tok73[1:] if not (len(g) == 5 and g.startswith("00") and g[2:].isdigit() and int(g) in range(25, 600, 25))]
        s73 = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(cl73) if i not in (len(cl73) - 3, len(cl73) - 2))[:898]
        ct73 = np.array([int(c) if c.isdigit() else -1 for c in s73], dtype=np.int32)
        sc73 = float(score_inv(ct73, inv_028, tb))
        sc73_52 = float(score_inv(ct73, inv_028_52, tb))
        a73 = ctrl_1a(ct73, W, tb, 5000, 202612274)
        b73 = ctrl_1b(ct73, inv_028, tb, 5000, 202612275)
        cross["9173"] = {
            "length": len(s73),
            "score_order028_25": sc73,
            "score_order028_52": sc73_52,
            "ctrl1a_z": float((sc73 - a73.mean()) / a73.std()),
            "ctrl1a_ge": int((a73 >= sc73).sum()),
            "ctrl1b_z": float((sc73 - b73.mean()) / b73.std()),
            "ctrl1b_ge": int((b73 >= sc73).sum()),
        }
        print(f"Blind cross-check #9173 (L={len(s73)}): sc(2,5)={sc73:+.4f} vs sc(5,2)={sc73_52:+.4f} | z1a={cross['9173']['ctrl1a_z']:+.2f} z1b={cross['9173']['ctrl1b_z']:+.2f}", flush=True)

    f9187 = hunt_dir / "tr_9187.txt"
    if f9187.is_file():
        t87 = f9187.read_text(encoding="utf-8")
        tok87 = " ".join(ln.split(":", 1)[1].strip() for ln in t87.splitlines() if re.match(r"^L\d+:", ln)).split()
        # Clean #9187: strip 00250 (garbled 00025 counter), 00050, 00075, and second copy of repeated 35595 03417
        cl87, seen_rep, i = [], False, 1
        while i < len(tok87):
            g = tok87[i]
            if g in ("00250", "00050", "00075"):
                i += 1
                continue
            if g == "35595" and i + 1 < len(tok87) and tok87[i + 1] == "03417":
                if seen_rep:
                    i += 2
                    continue
                seen_rep = True
            cl87.append(g)
            i += 1
        s87 = "".join((g[:2] + g[3:]) if idx < 10 else g for idx, g in enumerate(cl87) if idx not in (len(cl87) - 3, len(cl87) - 2))[:356]
        ct87 = np.array([int(c) if c.isdigit() else -1 for c in s87], dtype=np.int32)
        sc87 = float(score_inv(ct87, inv_028, tb))
        sc87_52 = float(score_inv(ct87, inv_028_52, tb))
        a87 = ctrl_1a(ct87, W, tb, 5000, 202612276)
        b87 = ctrl_1b(ct87, inv_028, tb, 5000, 202612277)
        cross["9187_cleaned_sibling_witness"] = {
            "length": len(s87),
            "note": "Polish CAW-WBH sibling witness of Nr. 725 after stripping garbled 00250 counter and copying repeat 35595 03417",
            "score_order028_25": sc87,
            "score_order028_52": sc87_52,
            "ctrl1a_z": float((sc87 - a87.mean()) / a87.std()),
            "ctrl1a_ge": int((a87 >= sc87).sum()),
            "ctrl1b_z": float((sc87 - b87.mean()) / b87.std()),
            "ctrl1b_ge": int((b87 >= sc87).sum()),
        }
        print(f"Blind cross-check #9187 cleaned (L={len(s87)}): sc(2,5)={sc87:+.4f} vs sc(5,2)={sc87_52:+.4f} | z1a={cross['9187_cleaned_sibling_witness']['ctrl1a_z']:+.2f} z1b={cross['9187_cleaned_sibling_witness']['ctrl1b_z']:+.2f}", flush=True)

    print(f"Total control runtime: {time.time() - t0:.1f}s")

    res = {
        "catalogue_ids": [12697, 9187],
        "dispatch": "SWET 725 (2 August 1921, Stefan Brodowski Berlin relaying Ionov to Lev Kamenev / Chicherin Moscow)",
        "order_id": "028",
        "width": W,
        "payload_digits": 356,
        "dinomes": 178,
        "observed_score": obs,
        "swapped_tail_52_score": obs_52,
        "unmapped_signs": 0,
        "control_1a_random_keys_5000": {
            "draws": 5000, "mean": float(c1a.mean()), "sd": float(c1a.std()), "max": float(c1a.max()),
            "ge": int((c1a >= obs).sum()), "z": float((obs - c1a.mean()) / c1a.std()),
        },
        "control_1b_shuffled_ct_5000": {
            "draws": 5000, "mean": float(c1b.mean()), "sd": float(c1b.std()), "max": float(c1b.max()),
            "ge": int((c1b >= obs).sum()), "z": float((obs - c1b.mean()) / c1b.std()),
        },
        "control_2_search_matched_sa_20": {
            "draws": 20, "restarts_per_draw": 48, "steps_per_restart": 25000,
            "mean": float(c2.mean()), "sd": float(c2.std()), "max": float(c2.max()),
            "ge": int((c2 >= obs).sum()), "z": float((obs - c2.mean()) / c2.std()),
            "scores": [float(x) for x in c2],
        },
        "blind_cross_checks": cross,
    }
    (here / "control_results.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("Saved control_results.json")


if __name__ == "__main__":
    main()
