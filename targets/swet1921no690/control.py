#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #6337 (swet1921no690, Order 088, w=22).

Uses strictly frozen external assets from cyphersolver_repo:
  - targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}
  - targets/swet1921_latin/key.tsv + lang/cache/de-modern.o4.ns.npy (for companion #11256 blind cross-check)
Runs:
  - Control 1a: 5,000 random width-22 column orders on #6337
  - Control 1b: 5,000 digit-shuffled ciphertexts under Order 088 on #6337
  - Control 2 : 20 search-matched SA refits (48 restarts x 25,000 steps + 2-opt polish) on shuffled #6337 CTs
  - Blind cross-check on German companion wire #11256 (Nr. 594, 2 July 1921, L=234) under Order 088.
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
ORDER_088 = np.array(
    [6, 12, 18, 3, 7, 8, 20, 5, 21, 9, 2, 16, 1, 4, 19, 11, 15, 17, 10, 0, 14, 13],
    dtype=np.int32,
)
W = 22
GAP_BODY_INDEX = 108

# Scan-verified German companion wire #11256 (CAW-WBH I.301.8.660/2 pp. 89-90, Nr. 594, 2 July 1921)
WIRE_11256_GROUPS = (
    "71395 69906 26202 51529 59052 85895 "
    "59039 84701 68055 30478 81446 36687 "
    "35986 69949 42372 81606 29022 34701 "
    "26743 21572 79466 32386 87727 81118 "
    "66029 00025 71222 40910 64104 08512 "
    "91646 06240 04241 16459 27933 28130 "
    "13298 76476 36448 72246 62687 86762 "
    "28331 69929 72256 80507 24605 36995 "
    "20028 75910 18104 00050 78768 64870"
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


def make_de_char_table(path: Path):
    tbl = {}
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 2 and len(p[0].strip()) == 2 and p[0].strip().isdigit():
            tbl[p[0].strip()] = p[1].strip()
    chars = np.full((100, 3), -2, dtype=np.int32)
    lens = np.zeros(100, dtype=np.int32)
    for i in range(100):
        v = tbl.get(f"{i:02d}", "?")
        if v.isalpha():
            lens[i] = len(v)
            for j, ch in enumerate(v.lower()):
                chars[i, j] = ord(ch) - 97
        else:
            lens[i] = 1
            chars[i, 0] = -1
    return chars, lens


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


@njit(cache=True)
def score_de_b2c(ct, b2c, chars, lens, lp):
    n = ct.shape[0]
    w = b2c.shape[0]
    base = n // w
    rem = n % w
    grid = np.empty(n, dtype=np.int32)
    pos = 0
    for b in range(w):
        col = b2c[b]
        L = base + (1 if col < rem else 0)
        idx = col
        for _ in range(L):
            grid[idx] = ct[pos]
            pos += 1
            idx += w
    m = n // 2
    tot = 0.0
    n_win = 0
    c0 = c1 = c2 = -1
    run = 0
    for i in range(m):
        sg = grid[2 * i] * 10 + grid[2 * i + 1]
        k = lens[sg]
        for j in range(k):
            ch = chars[sg, j]
            if ch < 0:
                run = 0
            else:
                if run >= 3:
                    tot += lp[((c0 * 26 + c1) * 26 + c2) * 26 + ch]
                    n_win += 1
                c0, c1, c2 = c1, c2, ch
                run += 1
    return -15.0 if n_win == 0 else tot / n_win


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
def ctrl_de_1ab(ct, b2c, chars, lens, lp, n_draws, seed0):
    w = b2c.shape[0]
    n = ct.shape[0]
    s1a = np.empty(n_draws, dtype=np.float64)
    s1b = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 139)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        s1a[d] = score_de_b2c(ct, p, chars, lens, lp)
        s = ct.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
        s1b[d] = score_de_b2c(s, b2c, chars, lens, lp)
    return s1a, s1b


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
    swet_dir = repo / "targets" / "swet1921"
    tb = build_full_tb(swet_dir)

    txt = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = txt.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{5}", sec)
    body = [g for g in groups[1:] if g not in ("00025", "00050", "00075", "00100")]
    aligned = body[:GAP_BODY_INDEX] + ["?????"] + body[GAP_BODY_INDEX:]
    chunks = [(g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(aligned) if i not in (len(aligned) - 3, len(aligned) - 2)]
    raw_digits = "".join(chunks)
    assert len(raw_digits) == 540 and raw_digits.endswith("0000")
    payload = raw_digits[:-4]
    ct = np.array([int(c) if c.isdigit() else -1 for c in payload], dtype=np.int32)

    inv_088 = np.empty(W, dtype=np.int32)
    for b, c in enumerate(ORDER_088):
        inv_088[c] = b

    obs = float(score_inv(ct, inv_088, tb))
    print(f"Observed score #6337 (Order 088, w=22, L=536): {obs:+.6f}", flush=True)

    c1a = ctrl_1a(ct, W, tb, 5000, 633701)
    c1b = ctrl_1b(ct, inv_088, tb, 5000, 633702)
    print(f"Control 1a (5,000 random 22-col keys): mean={c1a.mean():+.4f} sd={c1a.std():.4f} max={c1a.max():+.4f} ge={int((c1a>=obs).sum())}/5000 z={(obs-c1a.mean())/c1a.std():+.2f}", flush=True)
    print(f"Control 1b (5,000 shuffled CTs)      : mean={c1b.mean():+.4f} sd={c1b.std():.4f} max={c1b.max():+.4f} ge={int((c1b>=obs).sum())}/5000 z={(obs-c1b.mean())/c1b.std():+.2f}", flush=True)

    rng = np.random.default_rng(633703)
    c2 = []
    for k in range(20):
        sh = ct.copy()
        rng.shuffle(sh)
        c2.append(sa_one(sh, W, tb, 48, 25000, 600000 + k * 10000))
    c2 = np.array(c2)
    print(f"Control 2  (20 search-matched SA)    : mean={c2.mean():+.4f} sd={c2.std():.4f} max={c2.max():+.4f} ge={int((c2>=obs).sum())}/20 z={(obs-c2.mean())/c2.std():+.2f}", flush=True)

    # Blind cross-check on German SWET-Latin companion #11256 (Nr. 594, L=234)
    de_lp = np.load(repo / "lang" / "cache" / "de-modern.o4.ns.npy").astype(np.float64)
    chars80, lens80 = make_de_char_table(repo / "targets" / "swet1921_latin" / "key.tsv")
    b11 = [g for g in WIRE_11256_GROUPS[1:] if g not in ("00025", "00050")]
    raw11 = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(b11) if i not in (len(b11) - 3, len(b11) - 2))
    pay11 = raw11[:-1]
    assert len(pay11) == 234
    ct11 = np.array([int(x) for x in pay11], dtype=np.int32)
    sc11 = float(score_de_b2c(ct11, ORDER_088, chars80, lens80, de_lp))
    de1a, de1b = ctrl_de_1ab(ct11, ORDER_088, chars80, lens80, de_lp, 5000, 1125699)
    print(f"Blind DE cross-check #11256 (L=234)  : sc={sc11:+.6f} | Ctrl 1a z={(sc11-de1a.mean())/de1a.std():+.2f} ({int((de1a>=sc11).sum())}/5000) | Ctrl 1b z={(sc11-de1b.mean())/de1b.std():+.2f} ({int((de1b>=sc11).sum())}/5000)", flush=True)

    res = {
        "catalogue_id": 6337,
        "target": "swet1921no690",
        "dispatch": "SWET 690 (21 July 1921, Viktor Kopp Berlin relaying Zarkh to Chicherin / Lezhava Moscow)",
        "order_id": "088",
        "width": W,
        "payload_digits": 536,
        "dinomes": 268,
        "gap_body_index": GAP_BODY_INDEX,
        "observed_score": obs,
        "unmapped_signs": 11,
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
        "german_blind_cross_check_11256": {
            "catalogue_id": 11256,
            "dispatch": "SWET-Latin Nr. 594 (2 July 1921, Brodowski Berlin -> Chicherin Moscow, for Koenen)",
            "length": 234,
            "model": "Frozen external lang/cache/de-modern.o4.ns.npy on frozen 80-cell targets/swet1921_latin/key.tsv",
            "observed_score": sc11,
            "random_key_5000": {
                "draws": 5000, "mean": float(de1a.mean()), "sd": float(de1a.std()), "max": float(de1a.max()),
                "ge": int((de1a >= sc11).sum()), "z": float((sc11 - de1a.mean()) / de1a.std()),
            },
            "shuffled_ct_5000": {
                "draws": 5000, "mean": float(de1b.mean()), "sd": float(de1b.std()), "max": float(de1b.max()),
                "ge": int((de1b >= sc11).sum()), "z": float((sc11 - de1b.mean()) / de1b.std()),
            },
        },
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"Saved control_results.json in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
