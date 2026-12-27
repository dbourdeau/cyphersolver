#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #9152 (swet1921no159a, Novel Order 056, w=21).

Evaluates Soviet 1921 SWET-RU Funkspruch Nr. 552 (21 June 1921, 444 payload digits / 222 pairs)
strictly against frozen external targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}
on BOTH unmodified single archival witnesses independently (zero cross-witness selection bias):
  - Witness 1 (CAW-WBH I.301.8.660/2 pp. 87-88, missing group 20 masked as ?????):
      Ctrl 1a (5,000 random w=21 orders), Ctrl 1b (5,000 shuffled CTs), Ctrl 2 (20 SA refits, 48x25,000)
  - Witness 2 (CAW-WBH I.301.8.660/2 p. 101, missing groups 41-42 & 4-digit slots masked):
      Observed score + Ctrl 1a (5,000 random w=21 orders) + Ctrl 1b (5,000 shuffled CTs) + Ctrl 2 (20 SA refits)
  - Also logs the score of the transparent archival two-witness collation for reference.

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
ORDER_056 = np.array(
    [4, 15, 11, 0, 10, 6, 13, 18, 12, 19, 3, 8, 5, 9, 2, 17, 7, 1, 14, 20, 16],
    dtype=np.int32,
)
PICK_W2_INDICES = {
    1, 7, 8, 11, 12, 13, 17, 18, 20, 23, 29, 31, 39, 40,
    43, 47, 51, 53, 59, 61, 62, 64, 73, 76, 77, 80, 82, 89,
}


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


def load_witnesses(here: Path):
    t1 = (here / "transcription_p87.txt").read_text(encoding="utf-8").split(
        "Verbatim Scan-Direct Ciphertext — Witness 1 (CAW-WBH I.301.8.660/2 pp. 87-88):"
    )[1]
    t2 = (here / "transcription_p101.txt").read_text(encoding="utf-8").split(
        "Verbatim Scan-Direct Ciphertext — Witness 2 (CAW-WBH I.301.8.660/2 p. 101):"
    )[1]
    g1 = [
        g
        for g in " ".join(ln.split(":", 1)[1].strip() for ln in t1.splitlines() if re.match(r"^L\d+:", ln)).split()
        if g not in ("00025", "00050", "00075", "00085")
    ]
    g2_all = [
        g
        for g in " ".join(ln.split(":", 1)[1].strip() for ln in t2.splitlines() if re.match(r"^L\d+:", ln)).split()
        if g not in ("00250", "00025", "00050", "00075")
    ]
    assert g2_all[0] == "40826"
    g2 = g2_all[1:]
    al1 = g1[:20] + [None] + g1[20:]
    al2 = g2[:41] + [None, None] + g2[41:]
    assert len(al1) == len(al2) == 93

    bg1 = ["?????" if g is None else g for g in al1]
    bg2 = []
    for g in al2:
        if g is None:
            bg2.append("?????")
        elif g == "6954":
            bg2.append("695?4")
        elif g == "4020":
            bg2.append("402?0")
        else:
            bg2.append(g)
    bg_coll = [al2[i] if i in PICK_W2_INDICES else al1[i] for i in range(93)]
    assert all(g is not None and len(g) == 5 and "?" not in g for g in bg_coll)

    def to_pay(bg):
        raw = "".join((g[:2] + g[3:]) if idx < 10 else g for idx, g in enumerate(bg) if idx not in (len(bg) - 3, len(bg) - 2))
        assert len(raw) == 445 and raw.endswith("0")
        return raw[:444]

    return to_pay(bg1), to_pay(bg2), to_pay(bg_coll)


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


def run_suite(pay: str, tb, seed_base: int):
    ct = np.array([int(x) if x.isdigit() else -1 for x in pay], dtype=np.int32)
    sc = float(score_b2c_ragged(ct, ORDER_056, tb))
    rk = ctrl_1a(ct, 21, tb, 5000, seed_base + 1)
    sh = ctrl_1b(ct, ORDER_056, tb, 5000, seed_base + 2)
    sa_n = []
    rng = np.random.default_rng(seed_base + 3)
    for k in range(20):
        s = ct.copy()
        rng.shuffle(s)
        sa_n.append(sa_null(s, 21, tb, 48, 25000, seed_base + 100 + k * 500))
    sa_n = np.array(sa_n)
    return {
        "score": round(sc, 6),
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
    }


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    swet_dir = find_swet_dir()
    key_map, tb = build_scoring_tensor(swet_dir)
    pay1, pay2, pay_coll = load_witnesses(here)

    pt1, unm1 = decode_str(pay1, ORDER_056, key_map)
    pt2, unm2 = decode_str(pay2, ORDER_056, key_map)
    ptc, unmc = decode_str(pay_coll, ORDER_056, key_map)

    s1 = run_suite(pay1, tb, 9152100)
    s2 = run_suite(pay2, tb, 9152200)
    ct_c = np.array([int(x) for x in pay_coll], dtype=np.int32)
    sc_coll = float(score_b2c_ragged(ct_c, ORDER_056, tb))

    res = {
        "catalogue_id": 9152,
        "target": "swet1921no159a",
        "order": "056",
        "novel_order": True,
        "width": 21,
        "digits": 444,
        "pairs": 222,
        "external_model": "targets/swet1921/dvp.u32.gz + key.tsv + contacts.tsv",
        "key_b2c": [int(x) for x in ORDER_056],
        "unmapped_witness1_p87": unm1,
        "unmapped_witness2_p101": unm2,
        "unmapped_two_witness_collated": unmc,
        "score_two_witness_collated": round(sc_coll, 6),
        "witness1_p87_88_unmodified": s1,
        "witness2_p101_unmodified": s2,
        "plaintext_witness1_p87": pt1,
        "plaintext_witness2_p101": pt2,
        "plaintext_two_witness_collated": ptc,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("plaintext_")}, indent=2))


if __name__ == "__main__":
    main()
