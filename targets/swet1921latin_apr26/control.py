#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #12679 (swet1921latin_apr26).

Evaluates Soviet 1921 SWET-Latin Funkspruch Nr 291 (23 April 1921, intercepted 26 April 1921,
NARA RG 59 M316 roll 42 frame 0247, Order 059, w=23, 816 payload digits / 408 pairs) strictly
against the frozen external German 4-gram model lang/cache/de-modern.o4.ns.npy and the frozen
80-cell substitution table targets/swet1921_latin/key.tsv (with comparison scores also logged
for the 90-cell extended_key.tsv and 92-cell +62=fi,+93=x confirmation):
  - Ctrl 1a: 5,000 random w=23 column orders (frozen 80-cell table)
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 059 (frozen 80-cell table)
  - Ctrl 1c: 5,000 length-preserving key-table redeals of the frozen 80-cell table
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
             over w=23 column orders on independently shuffled ciphertexts.

Usage:
  python control.py [path/to/cyphersolver_repo]
"""
import json
import re
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

ORDER_059 = np.array(
    [0, 19, 2, 10, 11, 14, 22, 7, 17, 12, 20, 5, 8, 13, 16, 18, 21, 3, 4, 1, 9, 15, 6],
    dtype=np.int32,
)
DROP_INDICES = (50, 55)  # 0-based in body (excl. opener & counters): 55195 and duplicate 54107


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
    raise FileNotFoundError(
        "Could not locate cyphersolver_repo (need lang/cache/de-modern.o4.ns.npy and targets/swet1921_latin/key.tsv); pass its path as argv[1]."
    )


def load_key_tsv(path: Path) -> dict[str, str]:
    tbl = {}
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 2 and len(p[0].strip()) == 2 and p[0].strip().isdigit():
            tbl[p[0].strip()] = p[1].strip()
    return tbl


def make_char_table(tbl: dict[str, str]):
    # Each pair 00..99 maps to up to 3 letters (0..25), or -1 for unknown/stop, -2 for unused slot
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
            chars[i, 0] = -1  # window break
    return chars, lens


@njit(cache=True)
def score_de_b2c(ct, b2c, chars, lens, lp):
    """Mean conditional 4-gram log-prob over all contiguous known-letter windows."""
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
        sg = grid[2 * i] * 10 + grid[2 * i + 1]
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
    if n_win == 0:
        return -15.0
    return tot / n_win


@njit(parallel=True, cache=True)
def ctrl_1a(ct, w, chars, lens, lp, n_draws, seed0):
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
def ctrl_1b(ct, b2c, chars, lens, lp, n_draws, seed0):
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
def sa_null(ct, w, chars, lens, lp, n_restarts, n_steps, seed0):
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


def load_payload(here: Path) -> str:
    tr_path = here / "transcription.txt"
    if tr_path.is_file():
        sec = tr_path.read_text(encoding="utf-8").split(
            "Verbatim Ciphertext (from WWI Cipher Repository witness):"
        )[1]
    else:
        rows = json.loads((here.parent / "ww1_soviet.json").read_text(encoding="utf-8"))
        sec = {r[0]: r for r in rows}[12679][5]
    sec = re.sub(r"[\[\]]", "", sec)
    grps = [t[:5] for t in sec.split() if re.fullmatch(r"[0-9]{5,6}", t)]
    clean = [g for g in grps if not (g.startswith("00") and int(g) in (25, 50, 75, 100, 125, 150, 175))]
    assert clean[0] == "79153"
    body = clean[1:]
    assert len(body) == 170
    assert body[50] == "55195" and body[54] == "54107" and body[55] == "54107"
    bg = [g for i, g in enumerate(body) if i not in DROP_INDICES]
    chunks = [
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
    ]
    raw = "".join(chunks)
    assert len(raw) == 820 and raw.endswith("0000")
    return raw[:816]


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    lat = repo / "targets" / "swet1921_latin"
    lp = np.load(repo / "lang" / "cache" / "de-modern.o4.ns.npy").astype(np.float64)

    tbl80 = load_key_tsv(lat / "key.tsv")
    tbl90 = load_key_tsv(lat / "extended_key.tsv")
    tbl92 = dict(tbl90)
    tbl92["62"] = "fi"
    tbl92["93"] = "x"

    chars80, lens80 = make_char_table(tbl80)
    chars90, lens90 = make_char_table(tbl90)
    chars92, lens92 = make_char_table(tbl92)

    pay = load_payload(here)
    ct = np.array([int(x) for x in pay], dtype=np.int32)

    # Decode pairs
    w, n = 23, 816
    base, rem = divmod(n, w)
    cols = [""] * w
    pos = 0
    for col in ORDER_059:
        L = base + (1 if col < rem else 0)
        cols[col] = pay[pos : pos + L]
        pos += L
    s_dec = "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))
    prs = [s_dec[i : i + 2] for i in range(0, 816, 2)]
    prs_int = [int(p) for p in prs]

    pt80 = "".join(tbl80.get(p, "?") for p in prs)
    pt90 = "".join(tbl90.get(p, "?") for p in prs)
    pt92 = "".join(tbl92.get(p, "?") for p in prs)

    sc80 = float(score_de_b2c(ct, ORDER_059, chars80, lens80, lp))
    sc90 = float(score_de_b2c(ct, ORDER_059, chars90, lens90, lp))
    sc92 = float(score_de_b2c(ct, ORDER_059, chars92, lens92, lp))

    rk = ctrl_1a(ct, 23, chars80, lens80, lp, 5000, 1267901)
    sh = ctrl_1b(ct, ORDER_059, chars80, lens80, lp, 5000, 1267902)
    kr = ctrl_1c_key_redeals(prs_int, tbl80, lp, 5000, 1267903)
    sa_n = []
    rng = np.random.default_rng(1267904)
    for k in range(20):
        s = ct.copy()
        rng.shuffle(s)
        sa_n.append(sa_null(s, 23, chars80, lens80, lp, 48, 25000, 1267900 + k * 500))
    sa_n = np.array(sa_n)

    res = {
        "catalogue_id": 12679,
        "target": "swet1921latin_apr26",
        "order": "059",
        "order_source": "targets/swet1921/pool.tsv (existing Russian SWET order 059, first application to SWET-Latin)",
        "width": 23,
        "digits": 816,
        "pairs": 408,
        "dropped_surplus_body_indices": list(DROP_INDICES),
        "dropped_surplus_groups": ["55195", "54107"],
        "external_model": "lang/cache/de-modern.o4.ns.npy (order-4 German char LM, no spaces)",
        "key_b2c": [int(x) for x in ORDER_059],
        "observed_scores": {
            "frozen_80_cell": round(sc80, 6),
            "extended_90_cell": round(sc90, 6),
            "confirmed_92_cell_plus_62fi_93x": round(sc92, 6),
        },
        "unmapped_pairs": {
            "frozen_80_cell": sum(1 for p in prs if tbl80.get(p, "?") == "?"),
            "extended_90_cell": sum(1 for p in prs if tbl90.get(p, "?") == "?"),
            "confirmed_92_cell_plus_62fi_93x": sum(1 for p in prs if tbl92.get(p, "?") == "?"),
        },
        "controls_basis": "frozen 80-cell targets/swet1921_latin/key.tsv against lang/cache/de-modern.o4.ns.npy",
        "random_key_5000": {
            "n": 5000,
            "mean": round(float(rk.mean()), 6),
            "std": round(float(rk.std()), 6),
            "max": round(float(rk.max()), 6),
            "exceed": int((rk >= sc80).sum()),
            "z": round(float((sc80 - rk.mean()) / rk.std()), 2),
        },
        "shuffled_ct_5000": {
            "n": 5000,
            "mean": round(float(sh.mean()), 6),
            "std": round(float(sh.std()), 6),
            "max": round(float(sh.max()), 6),
            "exceed": int((sh >= sc80).sum()),
            "z": round(float((sc80 - sh.mean()) / sh.std()), 2),
        },
        "key_redeal_5000": {
            "n": 5000,
            "mean": round(float(kr.mean()), 6),
            "std": round(float(kr.std()), 6),
            "max": round(float(kr.max()), 6),
            "exceed": int((kr >= sc80).sum()),
            "z": round(float((sc80 - kr.mean()) / kr.std()), 2),
        },
        "sa_refit_20": {
            "n": 20,
            "restarts_per_null": 48,
            "steps_per_restart": 25000,
            "mean": round(float(sa_n.mean()), 6),
            "std": round(float(sa_n.std()), 6),
            "max": round(float(sa_n.max()), 6),
            "exceed": int((sa_n >= sc80).sum()),
            "z": round(float((sc80 - sa_n.mean()) / sa_n.std()), 2),
        },
        "plaintext_80": pt80,
        "plaintext_90": pt90,
        "plaintext_92": pt92,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {k: v for k, v in res.items() if not k.startswith("plaintext_")},
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
