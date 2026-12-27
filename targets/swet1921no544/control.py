#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #9170 (swet1921no544, Order 076, w=21).

Evaluates Soviet 1921 SWET-RU Funkspruch Nr. 544 (8 June 1921, CAW-WBH I.301.8.660/1 p. 93,
scan-direct transcription, 556 payload digits / 278 pairs, 273/278 mapped, Order 076 w=21)
strictly against frozen external assets in cyphersolver_repo:
  - targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}

Controls executed:
  1. Primary target Catalogue #9170 (556 digits / 278 pairs, 5 '?' from L03g10 6?106 + INS 00075+15):
     - Observed DVP score (mean over all 278 pairs, plus mean over 273 mapped pairs)
     - Local optimality: 2-opt swap check over all 210 column pairs
     - Ctrl 1a: 5,000 random w=21 column orders
     - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 076
     - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
                over w=21 column orders on independently shuffled ciphertexts
  2. Independent blind cross-check #1 on companion Catalogue #9079 (Funkspruch Nr. 313, 29 April 1921,
     CAW-WBH I.301.8.660/4 pp. 46-47, 420 payload digits / 210 pairs, 210/210 mapped):
     - Observed DVP score + 2-opt check + 5,000 random w=21 orders + 5,000 shuffled CTs
  3. Independent blind cross-check #2 on companion Catalogue #6486 (Funkspruch Nr. 191, 10 May 1921,
     CAW-WBH I.301.8.660/4 p. 127, 128 payload digits / 64 pairs, 64/64 mapped — "Viking" warning):
     - Observed DVP score + 2-opt check + 5,000 random w=21 orders + 5,000 shuffled CTs.

Usage:
  python control.py [path/to/cyphersolver_repo_or_targets_swet1921]
"""
import gzip
import json
import re
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

ABC_RU = "абвгдежзиклмнопрстуфхцчшщыьэюя"
ORDER_076 = np.array(
    [0, 13, 15, 6, 17, 8, 11, 12, 2, 10, 5, 16, 4, 19, 20, 3, 9, 14, 1, 7, 18],
    dtype=np.int32,
)
COUNTERS = {"00025", "00050", "00075", "00100", "00125"}

# Verbatim companion ciphertext #1: Catalogue #9079 (CAW-WBH I.301.8.660/4 pp. 46-47,
# Funkspruch Nr. 313, 29 April 1921; published transcript by David Oranchak, credited to oranchak).
COMPANION_9079_LINES = """
L01: 60842 37931 91247 92203 63804 91666
L02: 90071 24211 16015 42744 31045 40797
L03: 74379 40073 13445 39288 31437 94704
L04: 39397 26348 03621 59358 82558 60969
L05: 06100 00025 24410 38102 05143 57448
L06: 27826 01719 58101 11512 03262 35737
L07: 47557 18952 76120 49442 97002 94394
L08: 04343 31102 15147 37224 01397 07017
L09: 11945 43683 31603 00050 11713 22557
L10: 45710 53094 64315 75323 24874 62392
L11: 90119 71030 45419 24298 20200 38413
L12: 24814 00166 07972 29496 09032 39033
L13: 44738 73229 71296 21919 52495 00075
L14: 64337 87632 79981 78897 69075 42735
L15: 93858 20031 98660 18246 35001 22570
L16: 80686 48702
"""

# Verbatim companion ciphertext #2: Catalogue #6486 (CAW-WBH I.301.8.660/4 p. 127,
# Funkspruch Nr. 191, 10 May 1921; published transcript by David Oranchak, credited to oranchak).
# Late indicators: 37016 (076) and 43428 (128); final group 02700 has 3 payload digits + 2 fill zeros.
COMPANION_6486_LINES = """
L01: 24608 32149 95992 83300
L02: 57541 51666 67228 66381 34370 73879
L03: 89884 75412 03100 08501 38113 61981
L04: 11998 86612 56053 28330 03892 77142
L05: 38201 10094 11953 00025 45361 03740
L06: 20000 37016 43428 02700
"""


def find_repo_dir() -> Path:
    here = Path(__file__).resolve().parent
    cands = [
        here.parent.parent,
        here.parent,
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo"),
    ]
    if len(sys.argv) > 1:
        arg = Path(sys.argv[1]).resolve()
        cands.insert(0, arg)
        cands.insert(1, arg.parent.parent)
    for c in cands:
        if (c / "targets" / "swet1921" / "dvp.u32.gz").is_file():
            return c
    raise FileNotFoundError(
        "Could not locate cyphersolver_repo (need targets/swet1921/dvp.u32.gz); pass its path as argv[1]."
    )


def build_ru_scoring_tensor(swet_dir: Path):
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
            if {"ё": "е", "й": "и", "ъ": "ь"}.get(ch, ch) in ABC_RU
        )

    letters = [fold_word(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array(
        [sum(ABC_RU.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts],
        dtype=np.int64,
    )
    sizes = np.array(list(map(len, contexts)), dtype=np.int64)
    gain = np.zeros((101, 101, 101), dtype=float)
    for i, text in enumerate(letters[:100]):
        a2, size, value = prefixes.copy(), sizes.copy(), np.zeros(len(contexts))
        for ch in text:
            a2 = a2 * 30 + ABC_RU.index(ch)
            for j in range(4):
                mask = size == j
                value[mask] += np.log(prob[j + 1][a2[mask]])
            a2, size = a2 % 27000, np.minimum(size + 1, 3)
        gain[:, :, i] = np.clip(value - value[-1], -4.0, 3.5).reshape(101, 101)
    tb = (0.72 * pairs_tb[None, :, :] + 0.97 * gain).astype(np.float32)
    return key_map, tb


@njit(cache=True)
def score_ru(ct, b2c, tb):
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
        out[d] = score_ru(ct, p, tb)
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
        out[d] = score_ru(s, b2c, tb)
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
        cur_sc = score_ru(ct, cur, tb)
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
            c_sc = score_ru(ct, cand, tb)
            if c_sc >= cur_sc or np.random.random() < np.exp((c_sc - cur_sc) / T):
                cur = cand
                cur_sc = c_sc
                if cur_sc > b_sc:
                    b_sc = cur_sc
        scores[r] = b_sc
    return float(np.max(scores))


def count_improving_2opt(ct, b2c, tb):
    base_sc = float(score_ru(ct, b2c, tb))
    w = len(b2c)
    imp = 0
    for i in range(w):
        for j in range(i + 1, w):
            cand = b2c.copy()
            cand[i], cand[j] = cand[j], cand[i]
            if float(score_ru(ct, cand, tb)) > base_sc + 1e-9:
                imp += 1
    return imp, w * (w - 1) // 2


def load_9170_payload(tr_path: Path, dec: dict[str, str]):
    txt = tr_path.read_text(encoding="utf-8")
    sec = txt.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/1 p. 93):")[1]
    toks = [
        t.strip()
        for ln in sec.splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    assert len(toks) == 125, f"Expected 125 verbatim tokens, got {len(toks)}"
    assert toks[54:59] == ["00177", "87300", "20408", "12801", "23815"]
    assert toks[59:64] == ["00177", "83300", "20408", "12801", "23815"]
    # 1. Deduplicate verbatim 5-group repeat (drop 2nd run L05g12..L06g4)
    toks = toks[:59] + toks[64:]
    # 2. Pad short 4-char scan group 6106 -> 6?106 (no digit invented)
    idx_6106 = toks.index("6106")
    toks[idx_6106] = "6?106"
    # 3. Insert counter-proved missing group between 00075 and 00100 at 00075+15
    idx_075 = toks.index("00075")
    toks = toks[: idx_075 + 1 + 15] + ["?????"] + toks[idx_075 + 1 + 15 :]

    clean = [g for g in toks if g not in COUNTERS]
    assert len(clean) == 117 and clean[0] == "80462"
    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, c, e, b = lbl(early[:5]), lbl(early[5:]), lbl(late[:5]), lbl(late[5:])
    assert a == b == "076" and c == e == "556", f"9170 indicator mismatch: a={a}, b={b}, c={c}, e={e}"
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) == 560 and raw.endswith("00000")
    return raw[:556]


def load_companion_payload(lines_str: str, dec: dict[str, str], exp_len: int, exp_clean: int):
    toks = [
        t.strip()
        for ln in lines_str.strip().splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    clean = [g for g in toks if g not in COUNTERS]
    assert len(clean) == exp_clean, f"Expected {exp_clean} clean groups, got {len(clean)}"
    bg = clean[1:]
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) >= exp_len
    return raw[:exp_len]


def transpose_pairs(pay: str, order):
    w, n = len(order), len(pay)
    base, rem = divmod(n, w)
    cols = [""] * w
    pos = 0
    for col in order:
        L = base + (1 if col < rem else 0)
        cols[col] = pay[pos : pos + L]
        pos += L
    s = "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))
    return [s[i : i + 2] for i in range(0, n, 2)]


def summarize_null(obs: float, arr: np.ndarray) -> dict:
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


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    swet_ru = repo / "targets" / "swet1921"

    dec = {
        t: str(r)
        for r, ln in enumerate((swet_ru / "decimal.txt").read_text(encoding="utf-8").splitlines())
        for t in ln.strip().split()
    }
    key_ru, tb_ru = build_ru_scoring_tensor(swet_ru)

    # 1. Primary target Catalogue #9170 (556 digits / 278 pairs)
    pay9170 = load_9170_payload(here / "transcription.txt", dec)
    ct9170 = np.array([int(x) if x.isdigit() else -1 for x in pay9170], dtype=np.int32)
    prs9170 = transpose_pairs(pay9170, ORDER_076)
    pt9170 = "".join(key_ru.get(p, "?") if p.isdigit() else "?" for p in prs9170)
    mapped9170 = sum(1 for p in prs9170 if p.isdigit() and key_ru.get(p, "?") != "?")

    sc9170 = float(score_ru(ct9170, ORDER_076, tb_ru))
    sc9170_valid = sc9170 * (len(prs9170) / mapped9170)
    imp9170, tot_swaps = count_improving_2opt(ct9170, ORDER_076, tb_ru)
    rk9170 = ctrl_1a(ct9170, 21, tb_ru, 5000, 917001)
    sh9170 = ctrl_1b(ct9170, ORDER_076, tb_ru, 5000, 917002)
    sa_n = []
    rng = np.random.default_rng(917003)
    for k in range(20):
        s = ct9170.copy()
        rng.shuffle(s)
        sa_n.append(sa_null(s, 21, tb_ru, 48, 25000, 917000 + k * 500))
    sa_n = np.array(sa_n)

    # 2. Blind cross-check #1: Catalogue #9079 (420 digits / 210 pairs)
    pay9079 = load_companion_payload(COMPANION_9079_LINES, dec, 420, 89)
    ct9079 = np.array([int(x) for x in pay9079], dtype=np.int32)
    prs9079 = transpose_pairs(pay9079, ORDER_076)
    pt9079 = "".join(key_ru.get(p, "?") for p in prs9079)
    mapped9079 = sum(1 for p in prs9079 if key_ru.get(p, "?") != "?")
    sc9079 = float(score_ru(ct9079, ORDER_076, tb_ru))
    imp9079, _ = count_improving_2opt(ct9079, ORDER_076, tb_ru)
    rk9079 = ctrl_1a(ct9079, 21, tb_ru, 5000, 907901)
    sh9079 = ctrl_1b(ct9079, ORDER_076, tb_ru, 5000, 907902)

    # 3. Blind cross-check #2: Catalogue #6486 (128 digits / 64 pairs)
    pay6486 = load_companion_payload(COMPANION_6486_LINES, dec, 128, 31)
    ct6486 = np.array([int(x) for x in pay6486], dtype=np.int32)
    prs6486 = transpose_pairs(pay6486, ORDER_076)
    pt6486 = "".join(key_ru.get(p, "?") for p in prs6486)
    mapped6486 = sum(1 for p in prs6486 if key_ru.get(p, "?") != "?")
    sc6486 = float(score_ru(ct6486, ORDER_076, tb_ru))
    imp6486, _ = count_improving_2opt(ct6486, ORDER_076, tb_ru)
    rk6486 = ctrl_1a(ct6486, 21, tb_ru, 5000, 648601)
    sh6486 = ctrl_1b(ct6486, ORDER_076, tb_ru, 5000, 648602)

    res = {
        "catalogue_id": 9170,
        "target": "swet1921no544",
        "order": "076",
        "absent_from_pool_tsv": True,
        "prior_published_in_targets": ["targets/kopp1921no313", "targets/lutovinov1921no191"],
        "width": 21,
        "digits": 556,
        "pairs": 278,
        "pairs_mapped": mapped9170,
        "external_model": "targets/swet1921/dvp.u32.gz + key.tsv + contacts.tsv",
        "key_b2c": [int(x) for x in ORDER_076],
        "controls_basis": "scan-direct CAW-WBH I.301.8.660/1 p. 93 (deduplicated verbatim 5-group repeat, short 6106->6?106, missing group ????? at 00075+15; zero sense edits)",
        "primary_9170_ru_dvp": {
            "score_all_278_pairs": round(sc9170, 6),
            "score_mapped_273_pairs": round(sc9170_valid, 6),
            "improving_2opt_swaps": f"{imp9170}/{tot_swaps}",
            "random_key_5000": summarize_null(sc9170, rk9170),
            "shuffled_ct_5000": summarize_null(sc9170, sh9170),
            "sa_refit_20": {
                "restarts_per_null": 48,
                "steps_per_restart": 25000,
                **summarize_null(sc9170, sa_n),
            },
        },
        "blind_confirmation_9079": {
            "catalogue_id": 9079,
            "dispatch": "Funkspruch Nr. 313 (29 April 1921, Berlin -> Moscow, Chernyak -> Kobetsky)",
            "source": "CAW-WBH I.301.8.660/4 pp. 46-47 (oranchak transcript)",
            "digits": 420,
            "pairs": 210,
            "pairs_mapped": mapped9079,
            "score": round(sc9079, 6),
            "improving_2opt_swaps": f"{imp9079}/{tot_swaps}",
            "random_key_5000": summarize_null(sc9079, rk9079),
            "shuffled_ct_5000": summarize_null(sc9079, sh9079),
        },
        "blind_confirmation_6486": {
            "catalogue_id": 6486,
            "dispatch": "Funkspruch Nr. 191 (10 May 1921, Moscow -> Berlin, Lutovinov — 'Viking' spy warning)",
            "source": "CAW-WBH I.301.8.660/4 p. 127 (oranchak transcript)",
            "digits": 128,
            "pairs": 64,
            "pairs_mapped": mapped6486,
            "score": round(sc6486, 6),
            "improving_2opt_swaps": f"{imp6486}/{tot_swaps}",
            "random_key_5000": summarize_null(sc6486, rk6486),
            "shuffled_ct_5000": summarize_null(sc6486, sh6486),
        },
        "plaintext_9170_ru": pt9170,
        "plaintext_9079_ru": pt9079,
        "plaintext_6486_ru": pt6486,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("plaintext_")}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
