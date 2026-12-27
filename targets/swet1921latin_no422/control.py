#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #9042 (swet1921latin_no422, Order 082, w=19).

Evaluates bilingual SWET-Latin Funkspruch Nr. 422 (8 August 1921, Moscow -> Berlin, CAW-WBH
I.301.8.660/3 pp. 34 & 33, Order 082 from Russian pool.tsv, w=19, 226 digits / 113 dinomes)
strictly against frozen external lang/cache/de-modern.o4.ns.npy and frozen 80-cell
targets/swet1921_latin/key.tsv (plus comparison scores for 90-cell extended_key.tsv and
for the German opening clause pairs 0..56):
  - Ctrl 1a: 5,000 random w=19 column orders on #9042
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 082
  - Ctrl 1c: 5,000 length-preserving key-table redeals of frozen 80-cell table
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps).
"""
import json
import re
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

ORDER_082 = np.array(
    [5, 0, 2, 6, 17, 18, 3, 10, 11, 14, 9, 15, 1, 7, 8, 13, 16, 12, 4],
    dtype=np.int32,
)
W = 19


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
    raise FileNotFoundError("Could not locate cyphersolver_repo; pass path as argv[1].")


def load_key_tsv(path: Path) -> dict[str, str]:
    tbl = {}
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 2 and len(p[0].strip()) == 2 and p[0].strip().isdigit():
            tbl[p[0].strip()] = p[1].strip()
    return tbl


def make_char_table(tbl: dict[str, str]):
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
        d1 = grid[2 * i]
        d2 = grid[2 * i + 1]
        if d1 < 0 or d2 < 0:
            run = 0
            continue
        sg = d1 * 10 + d2
        k = lens[sg]
        for j in range(k):
            ch = chars[sg, j]
            if ch < 0:
                run = 0
            else:
                if run >= 3:
                    tot += lp[((c0 * 26 + c1) * 26 + c2) * 26 + ch]
                    n_win += 1
                c0 = c1
                c1 = c2
                c2 = ch
                run += 1
    return -15.0 if n_win == 0 else tot / n_win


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
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 131)
        s = ct.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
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


def ctrl_1c_key_redeals(pairs: list[int], tbl80: dict[str, str], lp: np.ndarray, n_draws: int, seed: int):
    rng = np.random.default_rng(seed)
    by_len = {1: [], 2: [], 3: []}
    vals = [tbl80.get(f"{i:02d}", "?") for i in range(100)]
    for i, v in enumerate(vals):
        if v.isalpha() and len(v) in by_len:
            by_len[len(v)].append(i)
    z = np.array(pairs, dtype=np.int32)
    chars0, lens0 = make_char_table(tbl80)
    out = np.empty(n_draws, dtype=np.float64)
    for d in range(n_draws):
        perm = np.arange(100, dtype=np.int32)
        for L, idxs in by_len.items():
            if len(idxs) > 1:
                p_idx = rng.permutation(idxs)
                for a, b in zip(idxs, p_idx):
                    perm[a] = b
        tot = 0.0
        n_win = 0
        c0 = c1 = c2 = -1
        run = 0
        for sg_raw in z:
            if sg_raw < 0:
                run = 0
                continue
            sg = int(perm[sg_raw])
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


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    lat = repo / "targets" / "swet1921_latin"
    lp = np.load(repo / "lang" / "cache" / "de-modern.o4.ns.npy").astype(np.float64)

    tbl80 = load_key_tsv(lat / "key.tsv")
    tbl90 = load_key_tsv(lat / "extended_key.tsv")
    chars80, lens80 = make_char_table(tbl80)
    chars90, lens90 = make_char_table(tbl90)

    tr = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = tr.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{4,5}", sec)
    body = [g for g in groups[1:] if g != "00025"]
    body = body[:11] + body[17:]
    body[body.index("2475")] = "247?5"
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(body) if i not in (len(body) - 3, len(body) - 2))
    payload = raw[:-4]
    assert len(payload) == 226
    ct = np.array([int(x) if x.isdigit() else -1 for x in payload], dtype=np.int32)

    base, rem = divmod(len(payload), W)
    cols = [""] * W
    pos = 0
    for col in ORDER_082:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    s_dec = "".join(cols[c][r] for r in range(base + 1) for c in range(W) if r < len(cols[c]))
    prs = [s_dec[i : i + 2] for i in range(0, len(s_dec), 2)]
    prs_int = [int(p) if p.isdigit() else -1 for p in prs]

    pt80 = "".join(tbl80.get(p, "?") if p.isdigit() else "?" for p in prs)
    pt90 = "".join(tbl90.get(p, "?") if p.isdigit() else "?" for p in prs)

    sc80 = float(score_de_b2c(ct, ORDER_082, chars80, lens80, lp))
    sc90 = float(score_de_b2c(ct, ORDER_082, chars90, lens90, lp))
    print(f"Observed #9042 de-modern.o4.ns: frozen 80-cell={sc80:+.6f} | extended 90-cell={sc90:+.6f}", flush=True)

    c1a = ctrl_1a_de(ct, W, chars80, lens80, lp, 5000, 904201)
    c1b = ctrl_1b_de(ct, ORDER_082, chars80, lens80, lp, 5000, 904202)
    c1c = ctrl_1c_key_redeals(prs_int, tbl80, lp, 5000, 904203)
    print(f"Ctrl 1a (5,000 random w=19 keys)   : mean={c1a.mean():+.4f} sd={c1a.std():.4f} max={c1a.max():+.4f} ge={int((c1a>=sc80).sum())}/5000 z={(sc80-c1a.mean())/c1a.std():+.2f}", flush=True)
    print(f"Ctrl 1b (5,000 shuffled CTs)       : mean={c1b.mean():+.4f} sd={c1b.std():.4f} max={c1b.max():+.4f} ge={int((c1b>=sc80).sum())}/5000 z={(sc80-c1b.mean())/c1b.std():+.2f}", flush=True)
    print(f"Ctrl 1c (5,000 key redeals)        : mean={c1c.mean():+.4f} sd={c1c.std():.4f} max={c1c.max():+.4f} ge={int((c1c>=sc80).sum())}/5000 z={(sc80-c1c.mean())/c1c.std():+.2f}", flush=True)

    rng = np.random.default_rng(904204)
    sa_n = []
    for k in range(20):
        s = ct.copy()
        rng.shuffle(s)
        sa_n.append(sa_null_de(s, W, chars80, lens80, lp, 48, 25000, 904200 + k * 500))
    sa_n = np.array(sa_n)
    print(f"Ctrl 2  (20 SA refits 48x25,000)   : mean={sa_n.mean():+.4f} sd={sa_n.std():.4f} max={sa_n.max():+.4f} ge={int((sa_n>=sc80).sum())}/20 z={(sc80-sa_n.mean())/sa_n.std():+.2f}", flush=True)

    res = {
        "catalogue_id": 9042,
        "target": "swet1921latin_no422",
        "order": "082",
        "order_source": "targets/swet1921/pool.tsv (existing Russian SWET order 082, first application to SWET-Latin)",
        "width": W,
        "digits": 226,
        "pairs": 113,
        "external_model": "lang/cache/de-modern.o4.ns.npy (order-4 German char LM, no spaces)",
        "key_b2c": [int(x) for x in ORDER_082],
        "observed_scores": {
            "frozen_80_cell": round(sc80, 6),
            "extended_90_cell": round(sc90, 6),
        },
        "unmapped_pairs": {
            "frozen_80_cell": pt80.count("?"),
            "extended_90_cell": pt90.count("?"),
        },
        "controls_basis_frozen_80_cell": {
            "random_key_5000": {
                "n": 5000, "mean": round(float(c1a.mean()), 6), "sd": round(float(c1a.std()), 6),
                "max": round(float(c1a.max()), 6), "ge": int((c1a >= sc80).sum()),
                "z": round(float((sc80 - c1a.mean()) / c1a.std()), 2),
            },
            "shuffled_ct_5000": {
                "n": 5000, "mean": round(float(c1b.mean()), 6), "sd": round(float(c1b.std()), 6),
                "max": round(float(c1b.max()), 6), "ge": int((c1b >= sc80).sum()),
                "z": round(float((sc80 - c1b.mean()) / c1b.std()), 2),
            },
            "key_redeal_5000": {
                "n": 5000, "mean": round(float(c1c.mean()), 6), "sd": round(float(c1c.std()), 6),
                "max": round(float(c1c.max()), 6), "ge": int((c1c >= sc80).sum()),
                "z": round(float((sc80 - c1c.mean()) / c1c.std()), 2),
            },
            "sa_refit_20": {
                "n": 20, "restarts_per_null": 48, "steps_per_restart": 25000,
                "mean": round(float(sa_n.mean()), 6), "sd": round(float(sa_n.std()), 6),
                "max": round(float(sa_n.max()), 6), "ge": int((sa_n >= sc80).sum()),
                "z": round(float((sc80 - sa_n.mean()) / sa_n.std()), 2),
                "scores": [round(float(x), 6) for x in sa_n],
            },
        },
        "plaintext_80": pt80,
        "plaintext_90": pt90,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Saved control_results.json in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
