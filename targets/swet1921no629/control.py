#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #9020 (swet1921no629, Order 029, w=31).

Uses strictly frozen external assets from targets/swet1921/ ({decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}).
Runs:
  - Control 1a: 5,000 random width-31 column orders on #9020
  - Control 1b: 5,000 digit-shuffled ciphertexts under Order 029 on #9020
  - Control 2 : 20 search-matched SA refits (48 restarts x 25,000 steps + 2-opt polish) on shuffled #9020 CTs
  - Blind cross-checks on companion D=4 wire #11263 (Nr. 281, 22 April 1921, L=788, Daimler/Mercedes aviation engines)
    and companion wire #9065 (Nr. 210, 9 April 1921, L=706).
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
ORDER_029 = np.array([
    11, 18, 14, 15, 28, 4, 16, 19, 0, 21, 10, 20, 29, 1, 2, 5,
    23, 6, 7, 17, 27, 9, 12, 26, 3, 8, 24, 22, 13, 30, 25,
], dtype=np.int32)
W = 31
GAP_BODY_INDEX = 36

# Companion wire #11263 (D=4, Nr. 281, 22 April 1921, CAW-WBH I.301.8.660/4 pp. 6-7, Oranchak 11263.txt)
WIRE_11263_GROUPS = (
    "86422 29713 35809 77229 43194 81915 81154 "
    "59120 81157 10649 10871 22794 32700 29165 "
    "77030 79113 91081 59017 00146 23406 87120 "
    "94135 33008 80562 57320 00025 11029 27049 "
    "09795 85174 46227 89797 62829 20088 03321 "
    "92801 62025 70000 18320 24404 97802 56142 "
    "94022 35951 04674 82183 80280 02110 28106 "
    "40659 26416 00050 66962 44435 11073 53794 "
    "01292 65884 78984 68903 52073 11324 74162 "
    "00265 24914 84474 64611 31303 01254 24313 "
    "16054 59420 48693 09253 13452 42065 73000 00075 "
    "10211 51532 31396 35912 71229 62706 83974 66812 "
    "53053 28256 08044 45844 26830 67340 95038 29398 "
    "17523 72455 88834 02258 49106 42209 83699 18125 "
    "64436 00100 86124 14453 89110 6212? 93307 87192 "
    "21291 38005 74571 50804 79110 94877 77320 57092 "
    "29744 26252 70372 36478 09219 82271 00142 47102 "
    "63232 91312 11758 00125 93962 14137 51079 614?2 "
    "53462 22929 70230 44074 92111 42336 67640 82531 "
    "06820 93800 77467 03483 24709 92151 11113 20138 "
    "45359 45392 06469 03422 76828 00150 20685 09220 "
    "29161 44059 03682 61499 25186 25186 92440 30407 "
    "12094 17402 27219 ?3500"
).split()

# Companion wire #9065 (Nr. 210, 9 April 1921, CAW-WBH I.301.8.660/3 pp. 105-106, Oranchak 9065.txt)
WIRE_9065_GROUPS = (
    "20468 11198 25931 87175 31820 42916 13786 "
    "54140 70368 58769 34687 35686 69317 45292 28290 "
    "42333 82420 89175 40035 03259 55322 10995 35393 "
    "82219 20892 00025 27198 69352 37190 12809 07802 "
    "13303 48157 06483 40321 84241 13573 31441 23980 "
    "92119 40493 72992 02932 90391 66865 37213 "
    "14261 87378 24499 17915 97879 00050 59504 "
    "00210 19113 98360 20610 53854 11971 49249 68555 "
    "58144 48249 21381 64112 57138 57426 84138 20316 "
    "02358 60457 36253 14578 20420 18125 13081 57821 "
    "00075 57257 57613 13214 80712 42087 94506 "
    "16145 94878 11284 93865 92439 89588 11272 82113 "
    "57530 57530 40635 68841 38052 48266 32604 "
    "13109 41144 10076 36158 00100 62658 05070 "
    "71676 30301 04509 18245 22330 68587 93108 "
    "31330 85024 07225 34873 87571 25779 37276 "
    "03435 77315 05848 19070 91184 21094 19415 "
    "32254 24257 00125 60188 30216 07198 14325 "
    "97400 41295 97278 97418 22832 49245 11272 "
    "06394 68854 86496 57100 52927 63057 50225 "
    "37434 54836 78579 30000"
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
    body = [g for g in groups[1:] if g not in ("00025", "00050", "00075", "00100", "00?25", "00150", "00175")]
    aligned = body[:GAP_BODY_INDEX] + ["?????"] + body[GAP_BODY_INDEX:]
    chunks = [(g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(aligned) if i not in (len(aligned) - 3, len(aligned) - 2)]
    payload = "".join(chunks)[:-2]
    assert len(payload) == 898
    ct = np.array([int(c) if c.isdigit() else -1 for c in payload], dtype=np.int32)

    inv_029 = np.empty(W, dtype=np.int32)
    for b, c in enumerate(ORDER_029):
        inv_029[c] = b

    obs = float(score_inv(ct, inv_029, tb))
    print(f"Observed score #9020 (Order 029, w=31, L=898): {obs:+.6f}", flush=True)

    c1a = ctrl_1a(ct, W, tb, 5000, 902001)
    c1b = ctrl_1b(ct, inv_029, tb, 5000, 902002)
    print(f"Control 1a (5,000 random 31-col keys): mean={c1a.mean():+.4f} sd={c1a.std():.4f} max={c1a.max():+.4f} ge={int((c1a>=obs).sum())}/5000 z={(obs-c1a.mean())/c1a.std():+.2f}", flush=True)
    print(f"Control 1b (5,000 shuffled CTs)      : mean={c1b.mean():+.4f} sd={c1b.std():.4f} max={c1b.max():+.4f} ge={int((c1b>=obs).sum())}/5000 z={(obs-c1b.mean())/c1b.std():+.2f}", flush=True)

    rng = np.random.default_rng(902003)
    c2 = []
    for k in range(20):
        sh = ct.copy()
        rng.shuffle(sh)
        c2.append(sa_one(sh, W, tb, 48, 25000, 902000 + k * 10000))
    c2 = np.array(c2)
    print(f"Control 2  (20 search-matched SA)    : mean={c2.mean():+.4f} sd={c2.std():.4f} max={c2.max():+.4f} ge={int((c2>=obs).sum())}/20 z={(obs-c2.mean())/c2.std():+.2f}", flush=True)

    # Blind cross-check #11263 (D=4, L=788; drop duplicate 25186, 6212->6212?)
    b63 = [g for g in WIRE_11263_GROUPS[1:] if g not in ("00025", "00050", "00075", "00100", "00125", "00150")]
    dup_idx = next(i for i in range(len(b63) - 1) if b63[i] == "25186" and b63[i + 1] == "25186")
    del b63[dup_idx + 1]
    pay63 = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(b63) if i not in (len(b63) - 3, len(b63) - 2))[:788]
    ct63 = np.array([int(c) if c.isdigit() else -1 for c in pay63], dtype=np.int32)
    sc63 = float(score_inv(ct63, inv_029, tb))
    a63 = ctrl_1a(ct63, W, tb, 5000, 1126301)
    b63_n = ctrl_1b(ct63, inv_029, tb, 5000, 1126302)
    print(f"Blind cross-check #11263 (L=788)     : sc={sc63:+.6f} | z1a={(sc63-a63.mean())/a63.std():+.2f} ({int((a63>=sc63).sum())}/5000) | z1b={(sc63-b63_n.mean())/b63_n.std():+.2f} ({int((b63_n>=sc63).sum())}/5000)", flush=True)

    # Blind cross-check #9065 (L=706)
    b65 = [g for g in WIRE_9065_GROUPS[1:] if g not in ("00025", "00050", "00075", "00100", "00125")]
    pay65 = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(b65) if i not in (len(b65) - 3, len(b65) - 2))[:706]
    ct65 = np.array([int(c) if c.isdigit() else -1 for c in pay65], dtype=np.int32)
    sc65 = float(score_inv(ct65, inv_029, tb))
    a65 = ctrl_1a(ct65, W, tb, 5000, 906501)
    b65_n = ctrl_1b(ct65, inv_029, tb, 5000, 906502)
    print(f"Blind cross-check #9065 (L=706)      : sc={sc65:+.6f} | z1a={(sc65-a65.mean())/a65.std():+.2f} ({int((a65>=sc65).sum())}/5000) | z1b={(sc65-b65_n.mean())/b65_n.std():+.2f} ({int((b65_n>=sc65).sum())}/5000)", flush=True)

    res = {
        "catalogue_id": 9020,
        "target": "swet1921no629",
        "dispatch": "SWET 629 (12 July 1921, Viktor Kopp Berlin -> Chicherin Moscow, Polish-Lithuanian Vilna negotiations)",
        "order_id": "029",
        "width": W,
        "payload_digits": 898,
        "dinomes": 449,
        "gap_body_index": GAP_BODY_INDEX,
        "observed_score": obs,
        "unmapped_signs": 17,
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
        "blind_cross_checks": {
            "11263_daimler_mercedes": {
                "catalogue_id": 11263, "length": 788, "observed_score": sc63,
                "ctrl1a_z": float((sc63 - a63.mean()) / a63.std()), "ctrl1a_ge": int((a63 >= sc63).sum()),
                "ctrl1b_z": float((sc63 - b63_n.mean()) / b63_n.std()), "ctrl1b_ge": int((b63_n >= sc63).sum()),
            },
            "9065": {
                "catalogue_id": 9065, "length": 706, "observed_score": sc65,
                "ctrl1a_z": float((sc65 - a65.mean()) / a65.std()), "ctrl1a_ge": int((a65 >= sc65).sum()),
                "ctrl1b_z": float((sc65 - b65_n.mean()) / b65_n.std()), "ctrl1b_ge": int((b65_n >= sc65).sum()),
            },
        },
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Saved control_results.json in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
