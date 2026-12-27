#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #9173 (swet1921no593, Order 028, w=29).

Evaluates Soviet 1921 SWET-RU Funkspruch Nr. 593 (1 July 1921, CAW-WBH I.301.8.660/1 p. 34,
scan-direct transcription, 898 payload digits / 449 pairs, 21 masked '?' digits) strictly
against frozen external targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}:
  - Observed score under 29-column Order 028 (..., 2, 5) + 2-opt optimality check (406 swaps)
  - Direct comparison against the swapped-tail variant (..., 5, 2) of targets/brodowski1921no582
  - Ctrl 1a: 5,000 random w=29 column orders
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 028 (..., 2, 5)
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
             over w=29 column orders on independently shuffled ciphertexts
  - Independent blind cross-check on companion Catalogue #12697 (swet1921no725, NARA M316-044-0498,
    356 payload digits / 178 pairs) under (..., 2, 5) vs (..., 5, 2) with 5,000 random w=29 orders.

Usage:
  python control.py [path/to/targets/swet1921_or_cyphersolver_repo]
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
ORDER_028_25 = np.array(
    [12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13, 16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 2, 5],
    dtype=np.int32,
)
ORDER_028_52 = np.array(
    [12, 17, 22, 7, 18, 20, 26, 15, 0, 4, 9, 1, 23, 6, 13, 16, 21, 24, 27, 10, 14, 28, 8, 3, 19, 25, 11, 5, 2],
    dtype=np.int32,
)
COUNTERS = {"00025", "00050", "00075", "00100", "00125", "00150", "00175"}


def find_swet_dir() -> Path:
    here = Path(__file__).resolve().parent
    cands = [
        here.parent / "swet1921",
        here.parent.parent / "targets" / "swet1921",
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921"),
    ]
    if len(sys.argv) > 1:
        arg = Path(sys.argv[1]).resolve()
        cands.insert(0, arg)
        cands.insert(1, arg / "targets" / "swet1921")
    for c in cands:
        if (c / "key.tsv").is_file() and (c / "dvp.u32.gz").is_file():
            return c
    raise FileNotFoundError(
        "Could not locate frozen targets/swet1921 directory; pass its path as argv[1]."
    )


def build_scoring_tensor(swet_dir: Path):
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
    if sum(pair_counts.values()) == 0:
        row_s = bi_counts.sum(1)
        for i in range(100):
            pair_counts[f"{i:02d}"] = int(row_s[i])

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
    pairs_tb = np.zeros((101, 101))
    pairs_tb[:100, :100] = base + 0.66 * contact
    pairs_tb[100, :100] = base

    def fold_word(v):
        if not v or v in ("?", ".", '"'):
            return ""
        return "".join(
            {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch)
            for ch in v.lower()
            if {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch) in ABC
        )

    letters = [fold_word(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array(
        [sum(ABC.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts],
        dtype=np.int64,
    )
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
    tb = (0.72 * pairs_tb[None, :, :] + 0.97 * gain).astype(np.float32)
    return key_map, tb


@njit(cache=True)
def score_b2c_ragged(ct, b2c, tb):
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
        out[d] = score_b2c_ragged(ct, p, tb)
    return out


@njit(parallel=True, cache=True)
def ctrl_1b(ct, b2c, tb, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    n = ct.shape[0]
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 131)
        s = ct.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
        out[d] = score_b2c_ragged(s, b2c, tb)
    return out


@njit(parallel=True, cache=True)
def sa_null(ct, w, tb, n_restarts, n_steps, seed0):
    scores = np.empty(n_restarts, dtype=np.float64)
    for r in prange(n_restarts):
        np.random.seed(seed0 + r * 7919)
        cur = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            cur[i], cur[j] = cur[j], cur[i]
        cur_sc = score_b2c_ragged(ct, cur, tb)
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
            c_sc = score_b2c_ragged(ct, cand, tb)
            if c_sc >= cur_sc or np.random.random() < np.exp((c_sc - cur_sc) / T):
                cur = cand
                cur_sc = c_sc
                if cur_sc > b_sc:
                    b_sc = cur_sc
        scores[r] = b_sc
    return float(np.max(scores))


def load_9173_payload(tr_path: Path, dec: dict[str, str]):
    txt = tr_path.read_text(encoding="utf-8")
    sec = txt.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/1 p. 34):")[1]
    toks = [
        t.rstrip(".=")
        for ln in sec.splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    assert len(toks) == 192, f"Expected 192 tokens, got {len(toks)}"
    clean = [g for g in toks if g not in COUNTERS]
    assert len(clean) == 185 and clean[0] == "68286"
    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, c, e, b = lbl(early[:5]), lbl(early[5:]), lbl(late[:5]), lbl(late[5:])
    assert a == b == "028" and c == e == "898", f"Indicator mismatch: a={a}, b={b}, c={c}, e={e}"
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) == 900 and raw.endswith("00")
    return raw[:898]


def decode_str(pay: str, order, key_map):
    w, n = len(order), len(pay)
    base, rem = divmod(n, w)
    cols = [""] * w
    pos = 0
    for col in order:
        L = base + (1 if col < rem else 0)
        cols[col] = pay[pos : pos + L]
        pos += L
    s = "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))
    prs = [s[i : i + 2] for i in range(0, n, 2)]
    pt = "".join(key_map.get(pr, f"[{pr}]") for pr in prs)
    unm = sum(1 for pr in prs if key_map.get(pr, "?") == "?")
    return pt, unm


def summarize(obs: float, arr: np.ndarray) -> dict:
    mu = float(arr.mean())
    sd = float(arr.std())
    return {
        "n": int(len(arr)),
        "mean": round(mu, 6),
        "std": round(sd, 6),
        "max": round(float(arr.max()), 6),
        "exceed": int((arr >= obs).sum()),
        "z": round(float((obs - mu) / sd), 2) if sd > 0 else 0.0,
    }


def count_improving_2opt(ct, b2c, tb):
    base_sc = float(score_b2c_ragged(ct, b2c, tb))
    w = len(b2c)
    imp = 0
    for i in range(w):
        for j in range(i + 1, w):
            cand = b2c.copy()
            cand[i], cand[j] = cand[j], cand[i]
            if float(score_b2c_ragged(ct, cand, tb)) > base_sc + 1e-9:
                imp += 1
    return imp, w * (w - 1) // 2


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    swet_dir = find_swet_dir()
    dec = {
        t: str(r)
        for r, ln in enumerate((swet_dir / "decimal.txt").read_text(encoding="utf-8").splitlines())
        for t in ln.strip().split()
    }
    key_map, tb = build_scoring_tensor(swet_dir)
    pay = load_9173_payload(here / "transcription.txt", dec)
    ct = np.array([int(x) if x.isdigit() else -1 for x in pay], dtype=np.int32)

    sc_25 = float(score_b2c_ragged(ct, ORDER_028_25, tb))
    sc_52 = float(score_b2c_ragged(ct, ORDER_028_52, tb))
    imp_25, tot_swaps = count_improving_2opt(ct, ORDER_028_25, tb)
    pt_25, unm_25 = decode_str(pay, ORDER_028_25, key_map)
    pt_52, unm_52 = decode_str(pay, ORDER_028_52, key_map)

    rk = ctrl_1a(ct, 29, tb, 5000, 917301)
    sh = ctrl_1b(ct, ORDER_028_25, tb, 5000, 917302)
    sa_n = []
    rng = np.random.default_rng(917303)
    for k in range(20):
        s = ct.copy()
        rng.shuffle(s)
        sa_n.append(sa_null(s, 29, tb, 48, 25000, 917300 + k * 500))
    sa_n = np.array(sa_n)

    # Also compare on companion #12697 (swet1921no725) if present alongside
    comp_725 = None
    tr725 = here.parent / "swet1921no725" / "transcription.txt"
    if tr725.is_file():
        t725 = tr725.read_text(encoding="utf-8")
        g725 = [g for g in re.findall(r"\b\d{5}\b", t725) if g not in COUNTERS]
        if len(g725) >= 77 and g725[0] == "42688":
            bg7 = g725[1:77]
            p7 = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg7) if i not in (len(bg7) - 3, len(bg7) - 2))[:356]
            ct7 = np.array([int(x) for x in p7], dtype=np.int32)
            sc7_25 = float(score_b2c_ragged(ct7, ORDER_028_25, tb))
            sc7_52 = float(score_b2c_ragged(ct7, ORDER_028_52, tb))
            rk7 = ctrl_1a(ct7, 29, tb, 5000, 1269709)
            comp_725 = {
                "catalogue_id": 12697,
                "target": "swet1921no725",
                "digits": 356,
                "score_order_028_2_5": round(sc7_25, 6),
                "score_order_028_5_2": round(sc7_52, 6),
                "margin_2_5_over_5_2": round(sc7_25 - sc7_52, 6),
                "random_key_5000": summarize(sc7_25, rk7),
            }

    res = {
        "catalogue_id": 9173,
        "target": "swet1921no593",
        "order": "028",
        "tail_variant": "..., 2, 5",
        "width": 29,
        "digits": 898,
        "pairs": 449,
        "unmapped_pairs_2_5": unm_25,
        "unmapped_pairs_5_2": unm_52,
        "external_model": "targets/swet1921/dvp.u32.gz + key.tsv + contacts.tsv",
        "key_b2c_2_5": [int(x) for x in ORDER_028_25],
        "key_b2c_5_2_brodowski1921no582": [int(x) for x in ORDER_028_52],
        "controls_basis": "strictly unmodified scan-direct CAW-WBH I.301.8.660/1 p. 34 (21 faint/bowl-only/overstruck digits masked as '?'; L04 g10 = 71173 visually verified)",
        "score_order_028_2_5": round(sc_25, 6),
        "score_order_028_5_2": round(sc_52, 6),
        "margin_2_5_over_5_2": round(sc_25 - sc_52, 6),
        "improving_2opt_swaps": f"{imp_25}/{tot_swaps}",
        "random_key_5000": summarize(sc_25, rk),
        "shuffled_ct_5000": summarize(sc_25, sh),
        "sa_refit_20": {
            "restarts_per_null": 48,
            "steps_per_restart": 25000,
            **summarize(sc_25, sa_n),
        },
        "companion_12697_comparison": comp_725,
        "plaintext_2_5": pt_25,
        "plaintext_5_2": pt_52,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("plaintext_")}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
