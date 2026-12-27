#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #9214 (swet1921no400, Order 020, w=29).

Evaluates Soviet 1921 SWET-RU Funkspruch Nr. 400 (19 May 1921, CAW-WBH I.301.8.660/1 pp. 85-87
scan-direct transcription, 956 payload digits / 478 pairs, deduplicated 10595 & 81226, 1 lost group
masked ????? at index 141) strictly against frozen external targets/swet1921/{decimal.txt, key.tsv,
contacts.tsv, dvp.u32.gz}:
  - Observed score + 2-opt optimality check (406 swaps)
  - Ctrl 1a: 5,000 random w=29 column orders
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 020
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
             over w=29 column orders on independently shuffled ciphertexts
  - Independent blind cross-checks on D=4 companion Catalogue #6672 (relay 180, 16 June 1921, 644 digits)
    and companion Catalogue #9069 (Nr. 265, 20 April 1921, 998 digits) with 5,000 random orders &
    5,000 shuffled CTs each.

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
ORDER_020 = np.array(
    [1, 6, 24, 2, 5, 8, 13, 0, 10, 17, 23, 9, 18, 28, 21, 22, 20, 25, 7, 12, 3, 11, 14, 16, 15, 4, 19, 27, 26],
    dtype=np.int32,
)
COUNTERS = {"00025", "00050", "00075", "00100", "00125", "00150", "00175", "00200"}
LOST_GROUP_INS_IDX = 141  # 16 groups after counter 00125 (between L22 g3 05992 and L22 g4 62368)

# Verbatim published companion ciphertexts (David Oranchak, swet_open/transcripts/6672.txt & 9069.txt)
COMPANION_6672_LINES = """
L01: 28640 41293 51719 13751 57448 18083 69507
L02: 11365 66365 02616 23472 40599 99754 39337
L03: 59806 33350 36920 24121 37200 74430
L04: 43182 40712 44084 59083 08843 00025
L05: 50024 36250 24718 49832 28835 13644
L06: 63378 05063 16541 63835 44103 02253
L07: 88302 02184 45374 80558 83708 04702
L08: 94091 03022 45483 02510 31266 48501
L09: 45290 00050 30495 60013 15302 34320
L10: 96989 44687 89183 28818 44022 13881
L11: 21682 21549 14184 27732 11313 08103
L12: 44313 66196 64343 45794 17095 86199
L13: 05966 13411 30300 00075 05061 92984
L14: 84846 84630 14780 23183 70426 15059
L15: 97726 69794 95957 33110 03179 55463
L16: 43924 92519 32234 81903 40802 08468
L17: 82004 84753 65219 56484 32556
L18: 90160 12838 78749 48455 90912
L19: 60150 09404 06167 63367 10243
L20: 77641 56607 58919 19178 12464
L21: 10337 08158 53472 85427 20940
L22: 84730 60965 48421 22652 96289
L23: 91938 00125 40421 97611 55991
L24: 74913 06732 30341 72224 65570
L25: 0455
"""

COMPANION_9069_LINES = """
L01: 80246 35256 10713 94249 55?32 50094 68216
L02: 31060 79414 07900 35811 88063 59150 04900
L03: 76567 70871 40239 82859 70328 52115 63115
L04: 44682 78183 43830 45961 00025 95703 37861
L05: 93982 70356 11630 07713 27164 84353 61271
L06: 46157 23389 29500 30749 19493 14230 38147
L07: 61219 97002 20704 61814 45781 00108 08052
L08: 50521 47258 00050 36179 64292 11010 ?0515
L09: 58331 70227 01083 25401 57957 50512 50219 04212
L10: 70644 72670 01557 95352 92607 39513 75758
L11: 14195 58655 98070 72473 87836 27009 00075
L12: 30045 73199 46324 72198 91058 57421 11164 00349
L13: 91432 17097 30053 17384 61262 78344 09033
L14: 11795 98041 52113 21052 81043 11302 57284
L15: 41009 22101 01913 00100 05401 22328 99629 71525
L16: 06449 13710 32916 04129 08364 67357 15731 20191
L17: 30915 40648 76515 27446 28073 16145 95902
L18: 49417 86262 30319 15412 47314 07204 00125
L19: 39092 64523 32012 02292 40208 72139 69046
L20: 21211 14591 71840 34500 93758 54711 10454
L21: 14538 61113 18090 68906 12209 37391 31135
L22: 21201 44028 07200 50182 00150 93868 48187
L23: 37170 12401 53304 67072 19992 24152 29930 68795
L24: 77962 92486 66408 06500 40484 11361 57724 53541
L25: 55038 16824 86140 91557 32907 04224 32925
L26: 00175 32613 22382 32403 83135 30792 05223
L27: 39743 68494 97326 32763 75775 77334 05189
L28: 05064 03481 21809 71946 21039 02541 70092
L29: 59395 52557 02454 87212 95019 00200 64527 21598
L30: 47678 78570 03800
"""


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


def load_9214_payload(tr_path: Path, dec: dict[str, str]) -> str:
    txt = tr_path.read_text(encoding="utf-8")
    sec = txt.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/1 pp. 85-87):")[1]
    toks = [
        t
        for ln in sec.splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    assert len(toks) == 205
    cl = [g for g in toks if g not in COUNTERS]
    dedup = []
    for g in cl:
        if g in ("10595", "81226") and dedup and dedup[-1] == g:
            continue
        dedup.append(g)
    assert len(dedup) == 196
    aligned = dedup[:LOST_GROUP_INS_IDX] + ["?????"] + dedup[LOST_GROUP_INS_IDX:]
    assert len(aligned) == 197 and aligned[0] == "2460"
    bg = aligned[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    assert lbl(early[:5]) == lbl(late[5:]) == "020" and lbl(early[5:]) == lbl(late[:5]) == "956"
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) == 960 and raw.endswith("0000")
    return raw[:956]


def clean_to_payload(clean, target_len):
    bg = clean[1:]
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) >= target_len
    return raw[:target_len]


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

    # 1. Primary #9214
    pay = load_9214_payload(here / "transcription.txt", dec)
    ct = np.array([int(x) if x.isdigit() else -1 for x in pay], dtype=np.int32)
    sc = float(score_b2c_ragged(ct, ORDER_020, tb))
    imp, tot_swaps = count_improving_2opt(ct, ORDER_020, tb)
    pt, unm = decode_str(pay, ORDER_020, key_map)

    rk = ctrl_1a(ct, 29, tb, 5000, 921401)
    sh = ctrl_1b(ct, ORDER_020, tb, 5000, 921402)
    sa_n = []
    rng = np.random.default_rng(921403)
    for k in range(20):
        s = ct.copy()
        rng.shuffle(s)
        sa_n.append(sa_null(s, 29, tb, 48, 25000, 921400 + k * 500))
    sa_n = np.array(sa_n)

    # 2. Blind confirmation on D=4 companion #6672 (644 digits; 90160 is garbled 00100 counter)
    t6 = [g for ln in COMPANION_6672_LINES.strip().splitlines() for g in ln.split(":", 1)[1].split()]
    c6 = [g for g in t6 if g not in {"00025", "00050", "00075", "90160", "00125"}]
    pay6 = clean_to_payload(c6, 644)
    ct6 = np.array([int(x) if x.isdigit() else -1 for x in pay6], dtype=np.int32)
    sc6 = float(score_b2c_ragged(ct6, ORDER_020, tb))
    imp6, _ = count_improving_2opt(ct6, ORDER_020, tb)
    pt6, unm6 = decode_str(pay6, ORDER_020, key_map)
    rk6 = ctrl_1a(ct6, 29, tb, 5000, 667201)
    sh6 = ctrl_1b(ct6, ORDER_020, tb, 5000, 667202)

    # 3. Blind confirmation on companion #9069 (Nr. 265, 998 digits)
    t9 = [g for ln in COMPANION_9069_LINES.strip().splitlines() for g in ln.split(":", 1)[1].split()]
    c9 = [g for g in t9 if g not in COUNTERS]
    pay9 = clean_to_payload(c9, 998)
    ct9 = np.array([int(x) if x.isdigit() else -1 for x in pay9], dtype=np.int32)
    sc9 = float(score_b2c_ragged(ct9, ORDER_020, tb))
    imp9, _ = count_improving_2opt(ct9, ORDER_020, tb)
    pt9, unm9 = decode_str(pay9, ORDER_020, key_map)
    rk9 = ctrl_1a(ct9, 29, tb, 5000, 906901)
    sh9 = ctrl_1b(ct9, ORDER_020, tb, 5000, 906902)

    res = {
        "catalogue_id": 9214,
        "target": "swet1921no400",
        "order": "020",
        "unpublished_order": True,
        "width": 29,
        "digits": 956,
        "pairs": 478,
        "unmapped_pairs": unm,
        "external_model": "targets/swet1921/dvp.u32.gz + key.tsv + contacts.tsv",
        "key_b2c": [int(x) for x in ORDER_020],
        "controls_basis": "strictly unmodified scan-direct CAW-WBH I.301.8.660/1 pp. 85-87 (4 '?' sheet digits preserved, duplicate 10595 & 81226 removed, 1 lost group masked ????? at index 141)",
        "score": round(sc, 6),
        "improving_2opt_swaps": f"{imp}/{tot_swaps}",
        "random_key_5000": summarize(sc, rk),
        "shuffled_ct_5000": summarize(sc, sh),
        "sa_refit_20": {
            "restarts_per_null": 48,
            "steps_per_restart": 25000,
            **summarize(sc, sa_n),
        },
        "blind_confirmation_6672": {
            "catalogue_id": 6672,
            "difficulty": 4,
            "dispatch": "Relay No. 180 (16 June 1921, Lutovinov -> Chicherin for Litvinov)",
            "source": "CAW-WBH I.301.8.660/5 pp. 67-68 (oranchak 6672.txt; garbled counter 90160 dropped)",
            "digits": 644,
            "pairs": 322,
            "unmapped_pairs": unm6,
            "score": round(sc6, 6),
            "improving_2opt_swaps": f"{imp6}/{tot_swaps}",
            "random_key_5000": summarize(sc6, rk6),
            "shuffled_ct_5000": summarize(sc6, sh6),
        },
        "blind_confirmation_9069": {
            "catalogue_id": 9069,
            "dispatch": "Funkspruch Nr. 265 (20 April 1921, Kopp -> Chicherin)",
            "source": "CAW-WBH I.301.8.660/4 pp. 13-15 (oranchak 9069.txt)",
            "digits": 998,
            "pairs": 499,
            "unmapped_pairs": unm9,
            "score": round(sc9, 6),
            "improving_2opt_swaps": f"{imp9}/{tot_swaps}",
            "random_key_5000": summarize(sc9, rk9),
            "shuffled_ct_5000": summarize(sc9, sh9),
        },
        "plaintext_9214": pt,
        "plaintext_6672": pt6,
        "plaintext_9069": pt9,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("plaintext_")}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
