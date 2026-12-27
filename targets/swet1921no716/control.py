#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #11245 (swet1921no716, Order 004, w=30).

Uses strictly frozen external assets from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}).
Runs:
  - Control 1a: 5,000 random width-30 column orders on #11245
  - Control 1b: 5,000 digit-shuffled ciphertexts under Order 004 on #11245
  - Control 2 : 20 search-matched SA refits (48 restarts x 25,000 steps + 2-opt polish) on shuffled #11245 CTs
  - Blind cross-check on intact companion wire #9073 (Nr. 273, 20 April 1921, L=650) under Order 004.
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
ORDER_004 = np.array([
    11, 14, 16, 25, 29, 8, 19, 26, 17, 0, 23, 12, 3, 13, 28,
    7, 10, 5, 24, 4, 6, 21, 20, 15, 9, 22, 1, 18, 27, 2,
], dtype=np.int32)
W = 30
GAP1_IDX = 39
GAP2_IDX = 73

# Companion wire #9073 (Nr. 273, 20 April 1921, CAW-WBH I.301.8.660/4 pp. 24-25, Oranchak 9073.txt;
# 3 four-digit fields padded with ? in their missing digit slots: 742?3, ?0765, 45?20)
WIRE_9073_GROUPS = (
    "80264 "
    "67692 31571 18157 36574 11414 06131 24404 "
    "34074 24928 14093 01004 74092 50134 00428 50110 "
    "44212 24231 23905 23095 09037 17025 85014 10305 "
    "13291 00025 12584 09630 96412 54270 10632 42073 "
    "49216 742?3 ?0765 96314 72443 51005 33560 53775 "
    "84675 67181 87410 59046 56242 39014 48292 62311 "
    "63117 06210 11318 00050 66196 44255 16851 84102 "
    "65196 46856 89289 52280 37485 10497 45950 52152 "
    "41800 51335 24094 18357 92232 11317 33225 91326 "
    "63411 14387 89443 47550 00801 00075 95459 41473 "
    "40529 35272 92683 54086 61111 19819 71391 10995 "
    "98212 22602 70208 72030 45?20 91116 19171 93360 "
    "29845 62288 67623 48226 34632 31390 03919 "
    "00100 94010 78129 10221 60109 46656 65200 73438 "
    "06192 50323 33267 01074 47602 73029 50812 "
    "81923 30080 24559 76691 78062 69285 95152 "
    "02442 60710 73818 29641 00125 24840 85673 09119 "
    "31176 58292 13650 80599 30000 27924 10804"
).split()


def find_repo_dir() -> Path:
    here = Path(__file__).resolve().parent
    cands = [
        here.parent.parent,
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo"),
    ]
    if len(sys.argv) > 1:
        cands.insert(0, Path(sys.argv[1]))
    for c in cands:
        if (c / "targets" / "swet1921" / "key.tsv").is_file() and (c / "targets" / "swet1921" / "dvp.u32.gz").is_file():
            return c
    raise FileNotFoundError("Could not locate cyphersolver_repo (need targets/swet1921/); pass path as argv[1].")


def build_full_tb(swet_dir: Path):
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


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    tb = build_full_tb(repo / "targets" / "swet1921")

    txt = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = txt.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{5}", sec)
    body = [g for g in groups[1:] if g not in ("00025", "00050", "00075", "00100", "00125")]
    aligned = body[:GAP1_IDX] + ["?????"] * 8 + body[GAP1_IDX:GAP2_IDX] + ["?????"] + body[GAP2_IDX:]
    payload = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(aligned) if i not in (len(aligned) - 3, len(aligned) - 2))
    assert len(payload) == 650
    ct = np.array([int(c) if c.isdigit() else -1 for c in payload], dtype=np.int32)

    inv_004 = np.empty(W, dtype=np.int32)
    for b, c in enumerate(ORDER_004):
        inv_004[c] = b

    obs = float(score_inv(ct, inv_004, tb))
    print(f"Observed score #11245 (Order 004, w=30, L=650): {obs:+.6f}", flush=True)

    c1a = ctrl_1a(ct, W, tb, 5000, 1124501)
    c1b = ctrl_1b(ct, inv_004, tb, 5000, 1124502)
    print(f"Control 1a (5,000 random 30-col keys): mean={c1a.mean():+.4f} sd={c1a.std():.4f} max={c1a.max():+.4f} ge={int((c1a>=obs).sum())}/5000 z={(obs-c1a.mean())/c1a.std():+.2f}", flush=True)
    print(f"Control 1b (5,000 shuffled CTs)      : mean={c1b.mean():+.4f} sd={c1b.std():.4f} max={c1b.max():+.4f} ge={int((c1b>=obs).sum())}/5000 z={(obs-c1b.mean())/c1b.std():+.2f}", flush=True)

    rng = np.random.default_rng(1124503)
    c2 = []
    for k in range(20):
        sh = ct.copy()
        rng.shuffle(sh)
        c2.append(sa_one(sh, W, tb, 48, 25000, 1124500 + k * 10000))
    c2 = np.array(c2)
    print(f"Control 2  (20 search-matched SA)    : mean={c2.mean():+.4f} sd={c2.std():.4f} max={c2.max():+.4f} ge={int((c2>=obs).sum())}/20 z={(obs-c2.mean())/c2.std():+.2f}", flush=True)

    # Blind cross-check on intact companion wire #9073 (Nr. 273, 20 April 1921, L=650)
    b73 = [g for g in WIRE_9073_GROUPS[1:] if g not in ("00025", "00050", "00075", "00100", "00125")]
    # In #9073, late indicators 27924 10804 stand at b73[-2:] after 30000; 10*4 + 122*5 = 650 exact payload digits
    raw73 = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(b73[:-2]))
    pay73 = raw73
    assert len(pay73) == 650, len(pay73)
    ct73 = np.array([int(c) if c.isdigit() else -1 for c in pay73], dtype=np.int32)
    sc73 = float(score_inv(ct73, inv_004, tb))
    a73 = ctrl_1a(ct73, W, tb, 5000, 907301)
    b73_n = ctrl_1b(ct73, inv_004, tb, 5000, 907302)
    print(f"Blind cross-check #9073 (L=650)      : sc={sc73:+.6f} | z1a={(sc73-a73.mean())/a73.std():+.2f} ({int((a73>=sc73).sum())}/5000) | z1b={(sc73-b73_n.mean())/b73_n.std():+.2f} ({int((b73_n>=sc73).sum())}/5000)", flush=True)

    res = {
        "catalogue_id": 11245,
        "target": "swet1921no716",
        "dispatch": "SWET 716 (29 July 1921, Viktor Kopp Berlin relaying Ionov to Kamenev on Berlin Famine Relief Committee)",
        "order_id": "004",
        "width": W,
        "payload_digits": 650,
        "dinomes": 325,
        "gap_body_indices": {"gap1_8_groups": GAP1_IDX, "gap2_1_group": GAP2_IDX},
        "observed_score": obs,
        "unmapped_signs": 50,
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
        "blind_cross_check_9073": {
            "catalogue_id": 9073, "length": 650, "observed_score": sc73,
            "ctrl1a_z": float((sc73 - a73.mean()) / a73.std()), "ctrl1a_ge": int((a73 >= sc73).sum()),
            "ctrl1b_z": float((sc73 - b73_n.mean()) / b73_n.std()), "ctrl1b_ge": int((b73_n >= sc73).sum()),
        },
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Saved control_results.json in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
