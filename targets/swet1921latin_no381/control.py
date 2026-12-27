#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #11247 (swet1921latin_no381, Order 011, w=26).

Evaluates German SWET-Latin Funkspruch Nr. 381 (27 July 1921, Moscow -> Berlin, CAW-WBH
I.301.8.660 part 1 PDF pp. 129-130, Order 011 from targets/swet1921/pool.tsv, w=26,
562 payload digits / 281 dinomes with 7 lost groups masked in the short 00060..00075 stretch)
strictly against the frozen external German 4-gram model lang/cache/de-modern.o4.ns.npy
and the frozen 80-cell table targets/swet1921_latin/key.tsv (with comparison metrics logged
for frozen 90-cell extended_key.tsv):
  - Ctrl 1a: 5,000 random w=26 column orders on #11247
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts (preserving '?' mask positions) under Order 011
  - Ctrl 1c: 5,000 length-preserving key-table redeals of frozen 80-cell table
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
"""
import json
import re
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

ORDER_011 = np.array(
    [4, 12, 19, 23, 25, 10, 0, 14, 21, 1, 15, 7, 18, 24, 3, 11, 8, 9, 22, 6, 17, 16, 2, 5, 13, 20],
    dtype=np.int32,
)
W = 26


def find_repo_dir() -> Path:
    here = Path(__file__).resolve().parent
    cands = [
        here.parent.parent,
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo"),
    ]
    if len(sys.argv) > 1:
        cands.insert(0, Path(sys.argv[1]))
    for c in cands:
        if (c / "lang" / "cache" / "de-modern.o4.ns.npy").is_file() and (
            c / "targets" / "swet1921_latin" / "key.tsv"
        ).is_file():
            return c
    raise FileNotFoundError("Could not locate cyphersolver_repo; pass its path as argv[1].")


def load_key_tsv(path: Path) -> dict[str, str]:
    tbl = {}
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 2 and len(p[0].strip()) == 2 and p[0].strip().isdigit():
            tbl[p[0].strip()] = p[1].strip()
    return tbl


def make_char_table(tbl: dict[str, str]):
    chars = np.full((101, 3), -2, dtype=np.int32)
    lens = np.zeros(101, dtype=np.int32)
    for i in range(100):
        v = tbl.get(f"{i:02d}", "?")
        if v.isalpha():
            lens[i] = len(v)
            for j, ch in enumerate(v.lower()):
                chars[i, j] = ord(ch) - 97
        else:
            lens[i] = 1
            chars[i, 0] = -1
    lens[100] = 1
    chars[100, 0] = -1
    return chars, lens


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
    c0 = -1
    c1 = -1
    c2 = -1
    run = 0
    for i in range(m):
        d1 = grid[2 * i]
        d2 = grid[2 * i + 1]
        sg = (d1 * 10 + d2) if (d1 >= 0 and d2 >= 0) else 100
        k = lens[sg]
        for j in range(k):
            ch = chars[sg, j]
            if ch < 0:
                run = 0
            else:
                if run >= 3:
                    idx4 = ((c0 * 26 + c1) * 26 + c2) * 26 + ch
                    tot += lp[idx4]
                    n_win += 1
                c0 = c1
                c1 = c2
                c2 = ch
                run += 1
    if n_win < 10:
        return -15.0
    return tot / n_win


@njit(parallel=True, cache=True)
def ctrl_1a_de(ct, w, chars, lens, lp, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 101)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        out[d] = score_de_b2c(ct, p, chars, lens, lp)
    return out


@njit(parallel=True, cache=True)
def ctrl_1b_de(ct, b2c, chars, lens, lp, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    n = ct.shape[0]
    valid = np.empty(n, dtype=np.int32)
    nv = 0
    for i in range(n):
        if ct[i] >= 0:
            valid[nv] = i
            nv += 1
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 131)
        s = ct.copy()
        for i in range(nv - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            ia = valid[i]
            ib = valid[j]
            s[ia], s[ib] = s[ib], s[ia]
        out[d] = score_de_b2c(s, b2c, chars, lens, lp)
    return out


@njit(parallel=True, cache=True)
def sa_null_de(ct, w, chars, lens, lp, n_restarts, n_steps, seed0):
    scores = np.empty(n_restarts, dtype=np.float64)
    for r in prange(n_restarts):
        np.random.seed(seed0 + r * 7919)
        cur = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            cur[i], cur[j] = cur[j], cur[i]
        cur_sc = score_de_b2c(ct, cur, chars, lens, lp)
        b_sc = cur_sc
        t0, t1 = 0.50, 0.004
        for st in range(n_steps):
            T = t0 * ((t1 / t0) ** (st / n_steps))
            cand = cur.copy()
            mv = np.random.randint(0, 3)
            if mv == 0:
                i = np.random.randint(0, w)
                j = np.random.randint(0, w)
                cand[i], cand[j] = cand[j], cand[i]
            elif mv == 1:
                i = np.random.randint(0, w)
                j = np.random.randint(0, w)
                if i != j:
                    v = cand[i]
                    if i < j:
                        for k in range(i, j):
                            cand[k] = cand[k + 1]
                    else:
                        for k in range(i, j, -1):
                            cand[k] = cand[k - 1]
                    cand[j] = v
            else:
                i = np.random.randint(0, w - 1)
                j = np.random.randint(i + 1, w)
                while i < j:
                    cand[i], cand[j] = cand[j], cand[i]
                    i += 1
                    j -= 1
            c_sc = score_de_b2c(ct, cand, chars, lens, lp)
            if c_sc >= cur_sc or np.random.random() < np.exp((c_sc - cur_sc) / T):
                cur = cand
                cur_sc = c_sc
                if cur_sc > b_sc:
                    b_sc = cur_sc
        scores[r] = b_sc
    return float(np.max(scores))


def ctrl_1c_key_redeals(pairs: list[int], tbl: dict[str, str], lp: np.ndarray, n_draws: int, seed: int):
    rng = np.random.default_rng(seed)
    by_len = {1: [], 2: [], 3: []}
    vals = [tbl.get(f"{i:02d}", "?") for i in range(100)]
    for i, v in enumerate(vals):
        if v.isalpha() and len(v) in by_len:
            by_len[len(v)].append(i)
    z = np.array(pairs, dtype=np.int32)
    chars0, lens0 = make_char_table(tbl)
    out = np.empty(n_draws, dtype=np.float64)
    for d in range(n_draws):
        perm = np.arange(101, dtype=np.int32)
        for L, idxs in by_len.items():
            if len(idxs) > 1:
                p_idx = rng.permutation(idxs)
                for a, b in zip(idxs, p_idx):
                    perm[a] = b
        zp = perm[z]
        tot = 0.0
        n_win = 0
        c0 = c1 = c2 = -1
        run = 0
        for sg in zp:
            k = int(lens0[sg])
            for j in range(k):
                ch = int(chars0[sg, j])
                if ch < 0:
                    run = 0
                else:
                    if run >= 3:
                        tot += float(lp[((c0 * 26 + c1) * 26 + c2) * 26 + ch])
                        n_win += 1
                    c0, c1, c2 = c1, c2, ch
                    run += 1
        out[d] = tot / max(1, n_win)
    return out


def summarize(obs, arr):
    mu = float(np.mean(arr))
    sd = float(np.std(arr))
    mx = float(np.max(arr))
    ge = int(np.sum(arr >= obs))
    z = (obs - mu) / sd if sd > 0 else 0.0
    return {
        "n": int(len(arr)), "mean": round(mu, 6), "sd": round(sd, 6),
        "max": round(mx, 6), "ge": ge, "z": round(z, 2), "p": round((ge + 1) / (len(arr) + 1), 6),
    }


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    lat_dir = repo / "targets" / "swet1921_latin"
    tbl80 = load_key_tsv(lat_dir / "key.tsv")
    tbl90 = load_key_tsv(lat_dir / "extended_key.tsv")
    lp = np.load(repo / "lang" / "cache" / "de-modern.o4.ns.npy").astype(np.float64)

    tr = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = tr.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{5}", sec)
    segs, cur = [], []
    for g in groups[1:]:
        if g in ("00025", "00060", "00075", "00900"):
            segs.append(cur); cur = []
        else:
            cur.append(g)
    segs.append(cur)
    body = segs[0] + segs[1] + segs[2][:16] + ["?????"] * 7 + segs[2][16:] + segs[3] + segs[4]
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(body) if i not in (len(body) - 3, len(body) - 2))
    payload = raw[:562]
    ct = np.array([int(c) if c.isdigit() else -1 for c in payload], dtype=np.int32)

    H, rem = divmod(len(payload), W)
    grid = [""] * len(payload)
    pos = 0
    for col in ORDER_011:
        L = H + (1 if col < rem else 0)
        for r in range(L):
            grid[col + r * W] = payload[pos]; pos += 1
    plain_d = "".join(grid)
    pair_ids = [int(plain_d[i:i+2]) if plain_d[i:i+2].isdigit() else 100 for i in range(0, len(plain_d), 2)]

    chars80, lens80 = make_char_table(tbl80)
    chars90, lens90 = make_char_table(tbl90)
    obs80 = float(score_de_b2c(ct, ORDER_011, chars80, lens80, lp))
    obs90 = float(score_de_b2c(ct, ORDER_011, chars90, lens90, lp))
    print(f"Observed #11247 (Order 011, w=26, L=562): 80c={obs80:+.6f} | 90c={obs90:+.6f}", flush=True)

    c1a_80 = ctrl_1a_de(ct, W, chars80, lens80, lp, 5000, 1124701)
    c1b_80 = ctrl_1b_de(ct, ORDER_011, chars80, lens80, lp, 5000, 1124702)
    c1c_80 = ctrl_1c_key_redeals(pair_ids, tbl80, lp, 5000, 1124703)

    c1a_90 = ctrl_1a_de(ct, W, chars90, lens90, lp, 5000, 1124711)
    c1b_90 = ctrl_1b_de(ct, ORDER_011, chars90, lens90, lp, 5000, 1124712)
    c1c_90 = ctrl_1c_key_redeals(pair_ids, tbl90, lp, 5000, 1124713)

    # Ctrl 2: 20 SA refits (48 restarts x 25,000 steps) on digit-shuffled nulls (preserving '?' positions)
    rng = np.random.default_rng(1124704)
    valid = np.where(ct >= 0)[0]
    c2_scores = []
    for k in range(20):
        s = ct.copy()
        s[valid] = rng.permutation(s[valid])
        sc_k = sa_null_de(s, W, chars80, lens80, lp, 48, 25000, 1124750 + k * 1000)
        c2_scores.append(sc_k)
        print(f"  Ctrl 2 refit {k+1:2d}/20: {sc_k:+.6f}", flush=True)
    c2_arr = np.array(c2_scores, dtype=np.float64)

    res = {
        "target": "swet1921latin_no381",
        "catalogue_id": 11247,
        "order": "011",
        "width": W,
        "model": "lang/cache/de-modern.o4.ns.npy",
        "observed_80cell": round(obs80, 6),
        "observed_90cell": round(obs90, 6),
        "ctrl_1a_random_key_80cell": summarize(obs80, c1a_80),
        "ctrl_1b_shuffled_ct_80cell": summarize(obs80, c1b_80),
        "ctrl_1c_key_redeal_80cell": summarize(obs80, c1c_80),
        "ctrl_2_sa_refit_80cell": summarize(obs80, c2_arr),
        "ctrl_1a_random_key_90cell": summarize(obs90, c1a_90),
        "ctrl_1b_shuffled_ct_90cell": summarize(obs90, c1b_90),
        "ctrl_1c_key_redeal_90cell": summarize(obs90, c1c_90),
        "runtime_sec": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_bytes((json.dumps(res, indent=2) + "\n").encode("utf-8"))
    print("\nSUMMARY (80-cell):", json.dumps({k: res[k] for k in ("observed_80cell","ctrl_1a_random_key_80cell","ctrl_1b_shuffled_ct_80cell","ctrl_1c_key_redeal_80cell","ctrl_2_sa_refit_80cell")}, indent=2))
    print("SUMMARY (90-cell):", json.dumps({k: res[k] for k in ("observed_90cell","ctrl_1a_random_key_90cell","ctrl_1b_shuffled_ct_90cell","ctrl_1c_key_redeal_90cell")}, indent=2))


if __name__ == "__main__":
    main()
