#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #6672 (swet1921no180a, Order 020, w=29).

Evaluates Soviet 1921 SWET-RU Relay No. 180 (16 June 1921, CAW-WBH I.301.8.660/5 pp. 67-68,
unmodified published transcript 6672.txt, 644 payload digits / 322 pairs) strictly against
frozen external targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}:
  - Observed score + 2-opt optimality check (406 swaps)
  - Ctrl 1a: 5,000 random w=29 column orders
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 020
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
             over w=29 column orders on independently shuffled ciphertexts
  - Independent blind cross-checks on scan-verified companion Catalogue #9214 (targets/swet1921no400,
    956 digits) and companion Catalogue #9069 (Nr. 265, 998 digits) with 5,000 random orders &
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
COUNTERS_6672 = {"00025", "00050", "00075", "90160", "00125"}  # 90160 sits at exact 00100 counter slot
COUNTERS_STD = {"00025", "00050", "00075", "00100", "00125", "00150", "00175", "00200"}

# Verbatim companion ciphertexts: #9214 (scan-verified swet1921no400) & #9069 (oranchak 9069.txt)
COMPANION_9214_LINES = """
L01: 2460
L02: 53311 00788 79265 79105 24020 14121 63284
L03: 24011 28947 41620 81230 62553 48240 43759
L04: 87424 95364 28481 68477 38212 39202 39135
L05: 00091 66421 71034 00025 10801 50119 05975
L06: 27273 49385 84880 43189 38981 42271 16140
L07: 26424 40427 20532 44105 93345 33368 79585
L08: 64321 08433 14974 54401 36942 05440 84008
L09: 72203 00050 47548 53500 33257 71921 47991
L10: 00719 60706 20177 90131 31882 32553 90524
L11: 13685 01240 15081 13358 08322 41601 52128
L12: 99447 40153 81144 00939 33934 47175 00075
L13: 89465 04237 43961 65792 19225 61170 41190
L14: 88024 2?913 72409 31827 52530 44852 31041
L15: 22180 22228 14275 9685? 10146 52256 00210
L16: 99506 08238 10844 11553 00100 38715 14920
L17: 28190 43410 75229 39253 46415 84143 36211
L18: 76039 42539 43557 08055 82143 41841 13714 17072
L19: 20704 48157 46338 41862 39159 48611 82828
L20: 93904 00125 05570 01657 86198 38447 21336
L21: 50024 15514 21526 08830 61000 56833 62100
L22: 44340 52159 05992 62368 02060 25771 873?9
L23: 28735 45230 53019 55629 31247 00150 15892
L24: 10595 10595 13683 71511 75362 30146 09157
L25: 67901 85324 18229 21792 09?93 39280 04059
L26: 29503 26130 81226 81226 43070 52613
L27: 60430 73481 96179 10012 80869 68404
L28: 00175 83816 22811 88164 75556 90949 51180
L29: 21527 50121 60883 22653 93854 69823 49078
L30: 62455 11063 07907 15427 10607 48353 49256
L31: 78570 90000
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


def load_6672_payload(tr_path: Path, dec: dict[str, str]) -> str:
    txt = tr_path.read_text(encoding="utf-8")
    sec = txt.split("Verbatim Published Ciphertext (CAW-WBH I.301.8.660/5 pp. 67-68, via oranchak 6672.txt):")[1]
    toks = [
        t
        for ln in sec.splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    assert len(toks) == 139
    clean = [g for g in toks if g not in COUNTERS_6672]
    assert len(clean) == 134 and clean[0] == "28640" and clean[-1] == "0455"
    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    assert lbl(early[:5]) == lbl(late[5:]) == "020" and lbl(early[5:]) == lbl(late[:5]) == "644"
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) == 644
    return raw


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

    # 1. Primary #6672
    pay = load_6672_payload(here / "transcription.txt", dec)
    ct = np.array([int(x) if x.isdigit() else -1 for x in pay], dtype=np.int32)
    sc = float(score_b2c_ragged(ct, ORDER_020, tb))
    imp, tot_swaps = count_improving_2opt(ct, ORDER_020, tb)
    pt, unm = decode_str(pay, ORDER_020, key_map)

    rk = ctrl_1a(ct, 29, tb, 5000, 667211)
    sh = ctrl_1b(ct, ORDER_020, tb, 5000, 667212)
    sa_n = []
    rng = np.random.default_rng(667213)
    for k in range(20):
        s = ct.copy()
        rng.shuffle(s)
        sa_n.append(sa_null(s, 29, tb, 48, 25000, 667200 + k * 500))
    sa_n = np.array(sa_n)

    # 2. Blind confirmation on scan-verified companion #9214 (swet1921no400)
    t4 = [g for ln in COMPANION_9214_LINES.strip().splitlines() for g in ln.split(":", 1)[1].split()]
    c4 = [g for g in t4 if g not in COUNTERS_STD]
    d4 = []
    for g in c4:
        if g in ("10595", "81226") and d4 and d4[-1] == g:
            continue
        d4.append(g)
    a4 = d4[:141] + ["?????"] + d4[141:]
    pay4 = clean_to_payload(a4, 956)
    ct4 = np.array([int(x) if x.isdigit() else -1 for x in pay4], dtype=np.int32)
    sc4 = float(score_b2c_ragged(ct4, ORDER_020, tb))
    imp4, _ = count_improving_2opt(ct4, ORDER_020, tb)
    pt4, unm4 = decode_str(pay4, ORDER_020, key_map)
    rk4 = ctrl_1a(ct4, 29, tb, 5000, 921411)
    sh4 = ctrl_1b(ct4, ORDER_020, tb, 5000, 921412)

    # 3. Blind confirmation on companion #9069 (Nr. 265, 998 digits)
    t9 = [g for ln in COMPANION_9069_LINES.strip().splitlines() for g in ln.split(":", 1)[1].split()]
    c9 = [g for g in t9 if g not in COUNTERS_STD]
    pay9 = clean_to_payload(c9, 998)
    ct9 = np.array([int(x) if x.isdigit() else -1 for x in pay9], dtype=np.int32)
    sc9 = float(score_b2c_ragged(ct9, ORDER_020, tb))
    imp9, _ = count_improving_2opt(ct9, ORDER_020, tb)
    pt9, unm9 = decode_str(pay9, ORDER_020, key_map)
    rk9 = ctrl_1a(ct9, 29, tb, 5000, 906911)
    sh9 = ctrl_1b(ct9, ORDER_020, tb, 5000, 906912)

    res = {
        "catalogue_id": 6672,
        "target": "swet1921no180a",
        "order": "020",
        "unpublished_order": True,
        "width": 29,
        "digits": 644,
        "pairs": 322,
        "unmapped_pairs": unm,
        "external_model": "targets/swet1921/dvp.u32.gz + key.tsv + contacts.tsv",
        "key_b2c": [int(x) for x in ORDER_020],
        "controls_basis": "strictly unmodified verbatim oranchak 6672.txt (CAW-WBH I.301.8.660/5 pp. 67-68; garbled counter 90160 dropped at exact 00100 position)",
        "score": round(sc, 6),
        "improving_2opt_swaps": f"{imp}/{tot_swaps}",
        "random_key_5000": summarize(sc, rk),
        "shuffled_ct_5000": summarize(sc, sh),
        "sa_refit_20": {
            "restarts_per_null": 48,
            "steps_per_restart": 25000,
            **summarize(sc, sa_n),
        },
        "blind_confirmation_9214": {
            "catalogue_id": 9214,
            "target": "swet1921no400",
            "dispatch": "Funkspruch Nr. 400 (19 May 1921, Lutovinov/Michalski -> Chicherin)",
            "source": "CAW-WBH I.301.8.660/1 pp. 85-87 (scan-verified companion)",
            "digits": 956,
            "pairs": 478,
            "unmapped_pairs": unm4,
            "score": round(sc4, 6),
            "improving_2opt_swaps": f"{imp4}/{tot_swaps}",
            "random_key_5000": summarize(sc4, rk4),
            "shuffled_ct_5000": summarize(sc4, sh4),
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
        "plaintext_6672": pt,
        "plaintext_9214": pt4,
        "plaintext_9069": pt9,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("plaintext_")}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
