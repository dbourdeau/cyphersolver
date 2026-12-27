#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #6455 (swet1921no183, Novel Order 014, w=29).

Evaluates Soviet 1921 SWET-RU Funkspruch Nr. 183 (5 April 1921, CAW-WBH I.301.8.660/4 p. 65
unmodified primary witness, 668 payload digits / 334 pairs) strictly against frozen external
targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}:
  - Ctrl 1a: 5,000 random w=29 column orders
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 014
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
             over w=29 column orders on independently shuffled ciphertexts
  - Blind holdout confirmation: applies Order 014 blind to companion #9176 (swet1921no614,
             CAW-WBH I.301.8.660/2 pp. 120-121 scan-direct) with 5,000 random w=29 orders.

Usage:
  python control.py [path/to/targets/swet1921]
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
ORDER_014 = np.array(
    [10, 22, 14, 1, 7, 18, 26, 2, 19, 27, 21, 0, 16, 8, 13, 17, 28, 5, 24, 9, 11, 12, 20, 3, 23, 4, 6, 25, 15],
    dtype=np.int32,
)


def find_swet_dir() -> Path:
    here = Path(__file__).resolve().parent
    cands = [
        here.parent / "swet1921",
        here / "swet1921",
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo\targets\swet1921"),
    ]
    if len(sys.argv) > 1:
        cands.insert(0, Path(sys.argv[1]))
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
        sg = 0 if (d1 < 0 or d2 < 0) else (d1 * 10 + d2)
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


def load_6455_payload(tr_path: Path):
    txt = tr_path.read_text(encoding="utf-8")
    sec = txt.split("Verbatim Primary Witness Ciphertext (CAW-WBH I.301.8.660/4 p. 65, typed):")[1]
    sec = sec.split("Independent Scan-Direct Secondary Witness")[0]
    toks = " ".join(ln.split(":", 1)[1].strip() for ln in sec.splitlines() if re.match(r"^L\d+:", ln)).split()
    i1 = toks.index("31521")
    i2 = toks.index("31521", i1 + 1)
    dedup = toks[:i1] + toks[i2:]
    clean = [g for g in dedup if g not in ("00250", "0050", "00025", "00050", "00075", "00100", "00125")]
    assert len(clean) == 139 and clean[0] == "80462"
    bg = clean[1:]
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) == 670 and raw.endswith("00")
    return clean, raw[:668]


def load_9176_payload(tr_path: Path):
    txt = tr_path.read_text(encoding="utf-8")
    sec = txt.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/2 pp. 120-121):")[1]
    toks = " ".join(ln.split(":", 1)[1].strip() for ln in sec.splitlines() if re.match(r"^P\d+_L\d+:", ln)).split()
    clean = [g for g in toks if g not in ("00025", ".0050", "00050", "00075", "00100", "00125")]
    assert len(clean) == 130 and clean[0] == "2648:"
    bg = clean[1:]
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) == 625 and raw.endswith("000")
    return raw[:622]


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
    pt = "".join(key_map.get(pr, "?") for pr in prs)
    unm = sum(1 for pr in prs if key_map.get(pr, "?") == "?")
    return pt, unm


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    swet_dir = find_swet_dir()
    key_map, tb = build_scoring_tensor(swet_dir)
    clean_typed, pay = load_6455_payload(here / "transcription.txt")
    ct = np.array([int(x) if x.isdigit() else -1 for x in pay], dtype=np.int32)

    sc = float(score_b2c_ragged(ct, ORDER_014, tb))
    rk = ctrl_1a(ct, 29, tb, 5000, 645501)
    sh = ctrl_1b(ct, ORDER_014, tb, 5000, 645502)
    sa_n = []
    rng = np.random.default_rng(645503)
    for k in range(20):
        s = ct.copy()
        rng.shuffle(s)
        sa_n.append(sa_null(s, 29, tb, 48, 25000, 645500 + k * 500))
    sa_n = np.array(sa_n)

    pt_typed, unm_typed = decode_str(pay, ORDER_014, key_map)

    # Also compute score on 2-witness archival collation (strictly substituting 8 scan-verified 660/1 groups)
    g_col = list(clean_typed)
    col_subs = {2: "00510", 9: "33835", 21: "50175", 24: "03427", 66: "63954", 81: "19315", 82: "97659", 108: "34639"}
    for idx, val in col_subs.items():
        g_col[idx] = val
    bg_c = g_col[1:]
    pay_c = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg_c) if i not in (len(bg_c) - 3, len(bg_c) - 2))[:668]
    ct_c = np.array([int(x) for x in pay_c], dtype=np.int32)
    sc_col = float(score_b2c_ragged(ct_c, ORDER_014, tb))
    pt_col, unm_col = decode_str(pay_c, ORDER_014, key_map)

    # Blind confirmation on #9176 (swet1921no614) if companion folder present
    blind = None
    tr9 = here.parent / "swet1921no614" / "transcription.txt"
    if tr9.is_file():
        pay9 = load_9176_payload(tr9)
        ct9 = np.array([int(x) if x.isdigit() else -1 for x in pay9], dtype=np.int32)
        sc9 = float(score_b2c_ragged(ct9, ORDER_014, tb))
        rk9 = ctrl_1a(ct9, 29, tb, 5000, 917609)
        pt9, unm9 = decode_str(pay9, ORDER_014, key_map)
        blind = {
            "catalogue_id": 9176,
            "target": "swet1921no614",
            "source": "CAW-WBH I.301.8.660/2 pp. 120-121 (independent scan-direct)",
            "digits": 622,
            "unmapped": unm9,
            "score": round(sc9, 6),
            "random_key_5000": {
                "n": 5000,
                "mean": round(float(rk9.mean()), 6),
                "std": round(float(rk9.std()), 6),
                "max": round(float(rk9.max()), 6),
                "exceed": int((rk9 >= sc9).sum()),
                "z": round(float((sc9 - rk9.mean()) / rk9.std()), 2),
            },
        }

    res = {
        "catalogue_id": 6455,
        "target": "swet1921no183",
        "order": "014",
        "novel_order": True,
        "width": 29,
        "digits": 668,
        "pairs": 334,
        "unmapped_primary_typed": unm_typed,
        "unmapped_two_witness_collated": unm_col,
        "external_model": "targets/swet1921/dvp.u32.gz + key.tsv + contacts.tsv",
        "key_b2c": [int(x) for x in ORDER_014],
        "score_primary_typed": round(sc, 6),
        "score_two_witness_collated": round(sc_col, 6),
        "controls_basis": "strictly unmodified primary witness CAW-WBH I.301.8.660/4 p. 65 (typed, zero cross-witness selection)",
        "random_key_5000": {
            "n": 5000,
            "mean": round(float(rk.mean()), 6),
            "std": round(float(rk.std()), 6),
            "max": round(float(rk.max()), 6),
            "exceed": int((rk >= sc).sum()),
            "z": round(float((sc - rk.mean()) / rk.std()), 2),
        },
        "shuffled_ct_5000": {
            "n": 5000,
            "mean": round(float(sh.mean()), 6),
            "std": round(float(sh.std()), 6),
            "max": round(float(sh.max()), 6),
            "exceed": int((sh >= sc).sum()),
            "z": round(float((sc - sh.mean()) / sh.std()), 2),
        },
        "sa_refit_20": {
            "n": 20,
            "restarts_per_null": 48,
            "steps_per_restart": 25000,
            "mean": round(float(sa_n.mean()), 6),
            "std": round(float(sa_n.std()), 6),
            "max": round(float(sa_n.max()), 6),
            "exceed": int((sa_n >= sc).sum()),
            "z": round(float((sc - sa_n.mean()) / sa_n.std()), 2),
        },
        "blind_confirmation_9176": blind,
        "plaintext_primary_typed": pt_typed,
        "plaintext_two_witness_collated": pt_col,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("plaintext_")}, indent=2))


if __name__ == "__main__":
    main()
