#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #6339 (swet1921no659, Order 052, w=24).

Evaluates Soviet 1921 bilingual SWET Funkspruch Nr. 659 (16 July 1921, CAW-WBH I.301.8.660/2 p. 15,
scan-direct transcription, 634 payload digits / 317 pairs; Russian pairs 1-245 -> German pairs 246-317
immediately after "понемецки") strictly against frozen external assets in cyphersolver_repo:
  - targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}
  - targets/swet1921_latin/{key.tsv, extended_key.tsv}
  - lang/cache/de-modern.o4.ns.npy

Controls executed:
  1. Full 634-digit payload (#6339) against frozen Russian DVP 4-gram + contact model (dvp.u32.gz):
     - Ctrl 1a: 5,000 random w=24 column orders
     - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 052
     - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
                over w=24 column orders on independently shuffled ciphertexts
  2. Russian main body (pairs 1-245, 490 digits) against frozen dvp.u32.gz:
     - Observed RU-body score + 5,000 random w=24 orders + 5,000 shuffled CTs + 2-opt check
  3. German tail (pairs 246-317, 144 digits = 72 pairs) against frozen lang/cache/de-modern.o4.ns.npy
     and targets/swet1921_latin/key.tsv (and extended_key.tsv):
     - Observed DE-tail score + 5,000 random w=24 orders (Ctrl DE-1a) + 5,000 shuffled CTs (Ctrl DE-1b)
       + 5,000 length-preserving key-table redeals (Ctrl DE-1c)
     - Contrast vs RU DVP score on pairs 246-317 (confirming mid-message table switch)
  4. Independent blind cross-check on companion Catalogue #9107 (Funkspruch Nr. 398, 19 May 1921,
     CAW-WBH I.301.8.660/4 pp. 138-139, 644 payload digits / 322 pairs):
     - Observed RU DVP score under Order 052 + 5,000 random w=24 orders + 5,000 shuffled CTs.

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
ORDER_052 = np.array(
    [1, 9, 15, 19, 22, 21, 3, 0, 13, 16, 4, 10, 20, 5, 11, 14, 23, 17, 6, 2, 18, 12, 7, 8],
    dtype=np.int32,
)
RU_PAIRS = 245  # 1-based pairs 1..245 (0-based 0..244) are Russian; pairs 246..317 (0-based 245..316) are German
COUNTERS_6339 = {"00025", "00050", "00075", "00100", "00125"}

# Verbatim companion ciphertext for Catalogue #9107 (CAW-WBH I.301.8.660/4 pp. 138-139, Funkspruch 398,
# 19 May 1921; published transcript by David Oranchak, swet_open/transcripts/9107.txt, credited to oranchak).
# Note: 00024 (L11 g2) and 00200 (L18 g3) sit at body positions (not 25-group counters) and are kept as payload.
COMPANION_9107_LINES = """
L01: 48602
L02: 70222 96782 17057 24967 30277 16054 54533
L03: 37299 03236 53414 34440 18613 26663 50572 02232
L04: 64639 04986 63174 27738 33241 11437 53221 21755
L05: 53700 00025 48439 59157 00113 19419 40354
L06: 43327 15421 53796 32913 28027 57867 92847 68849
L07: 48131 00761 02448 13206 09101 78591 50535 65757
L08: 02317 91560 06119 35745 00050 29763 31121 40110
L09: 17129 04945 05706 69372 33413 21222 ?0019
L10: 62930 99269 46035 98020 00480 40962 98839
L11: 25610 00024 10010 90792 09680 41944 39816
L12: 61381 00075 06149 45481 87390 55331 16331
L13: 21523 64493 75233 47934 30811 29175 85641
L14: 74163 14188 36205 78264 71392 85082 70735
L15: 62646 52731 04501 07893 47734 66934 00100
L16: 55993 97600 42870 83563 38283 04846 84171
L17: 97296 39714 47394 84594 23920 82095 70610
L18: 80432 20419 00200 05641 19063 91942 30162
L19: 73761 37108 57684 66858 00125 42482 65009 04809
L20: 44206 06574 05480 95444 80642 66340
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
        if (
            (c / "targets" / "swet1921" / "dvp.u32.gz").is_file()
            and (c / "targets" / "swet1921_latin" / "key.tsv").is_file()
            and (c / "lang" / "cache" / "de-modern.o4.ns.npy").is_file()
        ):
            return c
    raise FileNotFoundError(
        "Could not locate cyphersolver_repo (need targets/swet1921, targets/swet1921_latin, "
        "and lang/cache/de-modern.o4.ns.npy); pass its path as argv[1]."
    )


def load_key_tsv(path: Path) -> dict[str, str]:
    tbl = {}
    for ln in path.read_text(encoding="utf-8").splitlines()[1:]:
        p = ln.split("\t")
        if len(p) >= 2 and len(p[0].strip()) == 2 and p[0].strip().isdigit():
            tbl[p[0].strip()] = p[1].strip()
    return tbl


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


def make_de_char_table(tbl: dict[str, str]):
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
def score_ru_slice(ct, b2c, tb, p_start, p_end):
    """Score pair slice [p_start, p_end) under Russian DVP + contact tensor. Unknown digits reset context."""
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
    m = p_end - p_start
    for i in range(p_start, p_end):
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
def score_de_slice(ct, b2c, chars, lens, lp, p_start, p_end):
    """Mean conditional German 4-gram log-prob over contiguous known-letter windows in pair slice [p_start, p_end)."""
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
    tot = 0.0
    n_win = 0
    c0 = -1
    c1 = -1
    c2 = -1
    run = 0
    for i in range(p_start, p_end):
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
def ctrl_ru_1a(ct, w, tb, p_start, p_end, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 101)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        out[d] = score_ru_slice(ct, p, tb, p_start, p_end)
    return out


@njit(parallel=True, cache=True)
def ctrl_ru_1b(ct, b2c, tb, p_start, p_end, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    n = ct.shape[0]
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 131)
        s = ct.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
        out[d] = score_ru_slice(s, b2c, tb, p_start, p_end)
    return out


@njit(parallel=True, cache=True)
def ctrl_de_1a(ct, w, chars, lens, lp, p_start, p_end, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 107)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        out[d] = score_de_slice(ct, p, chars, lens, lp, p_start, p_end)
    return out


@njit(parallel=True, cache=True)
def ctrl_de_1b(ct, b2c, chars, lens, lp, p_start, p_end, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    n = ct.shape[0]
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 137)
        s = ct.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
        out[d] = score_de_slice(s, b2c, chars, lens, lp, p_start, p_end)
    return out


@njit(parallel=True, cache=True)
def sa_null_ru(ct, w, tb, p_start, p_end, n_restarts, n_steps, seed0):
    scores = np.empty(n_restarts, dtype=np.float64)
    for r in prange(n_restarts):
        np.random.seed(seed0 + r * 7919)
        cur = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            cur[i], cur[j] = cur[j], cur[i]
        cur_sc = score_ru_slice(ct, cur, tb, p_start, p_end)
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
            c_sc = score_ru_slice(ct, cand, tb, p_start, p_end)
            if c_sc >= cur_sc or np.random.random() < np.exp((c_sc - cur_sc) / T):
                cur = cand
                cur_sc = c_sc
                if cur_sc > b_sc:
                    b_sc = cur_sc
        scores[r] = b_sc
    return float(np.max(scores))


def ctrl_de_1c_key_redeals(pairs_int: list[int], tbl80: dict[str, str], lp: np.ndarray, n_draws: int, seed: int):
    rng = np.random.default_rng(seed)
    by_len = {1: [], 2: [], 3: []}
    for i in range(100):
        v = tbl80.get(f"{i:02d}", "?")
        if v.isalpha() and len(v) in by_len:
            by_len[len(v)].append(i)
    z = np.array(pairs_int, dtype=np.int32)
    chars0, lens0 = make_de_char_table(tbl80)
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
        out[d] = tot / max(1, n_win) if n_win > 0 else -15.0
    return out


def load_6339_payload(tr_path: Path, dec: dict[str, str]):
    txt = tr_path.read_text(encoding="utf-8")
    sec = txt.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/2 p. 15):")[1]
    toks = [
        t.rstrip(".-")
        for ln in sec.splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    clean = [g for g in toks if g not in COUNTERS_6339]
    assert len(clean) == 132 and clean[0] == "42168", f"Unexpected 6339 group count {len(clean)}"
    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, c, e, b = lbl(early[:5]), lbl(early[5:]), lbl(late[:5]), lbl(late[5:])
    assert a == b == "052" and c == e == "634", f"Indicator mismatch: a={a}, b={b}, c={c}, e={e}"
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) == 635 and raw.endswith("0"), f"Unexpected raw length {len(raw)}"
    return raw[:634]


def load_9107_payload(dec: dict[str, str]):
    toks = [
        t.strip()
        for ln in COMPANION_9107_LINES.strip().splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    # Keep 00024 (not multiple of 25) and L18 g3 00200 (body index 120, not a 25-group counter)
    clean = [toks[0]]
    for idx, g in enumerate(toks[1:], 1):
        if idx != 120 and len(g) == 5 and g.startswith("00") and g[2:].isdigit() and int(g) in range(25, 600, 25):
            continue
        clean.append(g)
    assert len(clean) == 134 and clean[0] == "48602", f"Unexpected 9107 group count {len(clean)}"
    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    a, c, e, b = lbl(early[:5]), lbl(early[5:]), lbl(late[:5]), lbl(late[5:])
    assert a == b == "052" and c == e == "644", f"9107 indicator mismatch: a={a}, b={b}, c={c}, e={e}"
    raw = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(bg) if i not in (len(bg) - 3, len(bg) - 2))
    assert len(raw) == 645 and raw.endswith("0"), f"Unexpected 9107 raw length {len(raw)}"
    return raw[:644]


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


def count_improving_2opt(ct, b2c, tb, p_start, p_end):
    base_sc = float(score_ru_slice(ct, b2c, tb, p_start, p_end))
    w = len(b2c)
    imp = 0
    for i in range(w):
        for j in range(i + 1, w):
            cand = b2c.copy()
            cand[i], cand[j] = cand[j], cand[i]
            if float(score_ru_slice(ct, cand, tb, p_start, p_end)) > base_sc + 1e-9:
                imp += 1
    return imp, w * (w - 1) // 2


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    swet_ru = repo / "targets" / "swet1921"
    swet_la = repo / "targets" / "swet1921_latin"

    dec = {
        t: str(r)
        for r, ln in enumerate((swet_ru / "decimal.txt").read_text(encoding="utf-8").splitlines())
        for t in ln.strip().split()
    }
    key_ru, tb_ru = build_ru_scoring_tensor(swet_ru)
    key_de80 = load_key_tsv(swet_la / "key.tsv")
    key_de90 = load_key_tsv(swet_la / "extended_key.tsv")
    chars80, lens80 = make_de_char_table(key_de80)
    chars90, lens90 = make_de_char_table(key_de90)
    lp_de = np.load(repo / "lang" / "cache" / "de-modern.o4.ns.npy").astype(np.float64)

    pay6339 = load_6339_payload(here / "transcription.txt", dec)
    ct6339 = np.array([int(x) if x.isdigit() else -1 for x in pay6339], dtype=np.int32)
    prs6339 = transpose_pairs(pay6339, ORDER_052)
    n_pairs = len(prs6339)
    assert n_pairs == 317

    pt_ru = "".join(key_ru.get(p, f"[{p}]") for p in prs6339[:RU_PAIRS])
    pt_de80 = "".join(key_de80.get(p, f"[{p}]") for p in prs6339[RU_PAIRS:])
    pt_de90 = "".join(key_de90.get(p, f"[{p}]") for p in prs6339[RU_PAIRS:])
    assert pt_de80 == pt_de90, "Expected identical German tail under key.tsv and extended_key.tsv"

    # 1. Full 634-digit wire RU DVP controls (including 20 SA refits 48 x 25,000)
    sc_full_ru = float(score_ru_slice(ct6339, ORDER_052, tb_ru, 0, n_pairs))
    rk_full = ctrl_ru_1a(ct6339, 24, tb_ru, 0, n_pairs, 5000, 633901)
    sh_full = ctrl_ru_1b(ct6339, ORDER_052, tb_ru, 0, n_pairs, 5000, 633902)
    sa_n = []
    rng = np.random.default_rng(633903)
    for k in range(20):
        s = ct6339.copy()
        rng.shuffle(s)
        sa_n.append(sa_null_ru(s, 24, tb_ru, 0, n_pairs, 48, 25000, 633900 + k * 500))
    sa_n = np.array(sa_n)
    imp_full, tot_swaps = count_improving_2opt(ct6339, ORDER_052, tb_ru, 0, n_pairs)

    # 2. Russian main body (pairs 1..245) DVP controls
    sc_ru_body = float(score_ru_slice(ct6339, ORDER_052, tb_ru, 0, RU_PAIRS))
    rk_ru_body = ctrl_ru_1a(ct6339, 24, tb_ru, 0, RU_PAIRS, 5000, 633911)
    sh_ru_body = ctrl_ru_1b(ct6339, ORDER_052, tb_ru, 0, RU_PAIRS, 5000, 633912)
    imp_ru_body, _ = count_improving_2opt(ct6339, ORDER_052, tb_ru, 0, RU_PAIRS)

    # 3. German tail (pairs 246..317) German 4-gram controls + RU DVP contrast
    sc_de_tail80 = float(score_de_slice(ct6339, ORDER_052, chars80, lens80, lp_de, RU_PAIRS, n_pairs))
    sc_de_tail90 = float(score_de_slice(ct6339, ORDER_052, chars90, lens90, lp_de, RU_PAIRS, n_pairs))
    sc_tail_as_ru = float(score_ru_slice(ct6339, ORDER_052, tb_ru, RU_PAIRS, n_pairs))
    rk_de = ctrl_de_1a(ct6339, 24, chars80, lens80, lp_de, RU_PAIRS, n_pairs, 5000, 633921)
    sh_de = ctrl_de_1b(ct6339, ORDER_052, chars80, lens80, lp_de, RU_PAIRS, n_pairs, 5000, 633922)
    de_tail_ints = [int(p) if p.isdigit() else -1 for p in prs6339[RU_PAIRS:]]
    kr_de = ctrl_de_1c_key_redeals(de_tail_ints, key_de80, lp_de, 5000, 633923)

    # 4. Blind cross-check on companion #9107 (644 digits = 322 pairs)
    pay9107 = load_9107_payload(dec)
    ct9107 = np.array([int(x) if x.isdigit() else -1 for x in pay9107], dtype=np.int32)
    prs9107 = transpose_pairs(pay9107, ORDER_052)
    pt9107 = "".join(key_ru.get(p, f"[{p}]") for p in prs9107)
    sc9107 = float(score_ru_slice(ct9107, ORDER_052, tb_ru, 0, len(prs9107)))
    rk9107 = ctrl_ru_1a(ct9107, 24, tb_ru, 0, len(prs9107), 5000, 910701)
    sh9107 = ctrl_ru_1b(ct9107, ORDER_052, tb_ru, 0, len(prs9107), 5000, 910702)
    imp_9107, _ = count_improving_2opt(ct9107, ORDER_052, tb_ru, 0, len(prs9107))

    res = {
        "catalogue_id": 6339,
        "target": "swet1921no659",
        "order": "052",
        "unpublished_order": True,
        "width": 24,
        "digits": 634,
        "pairs": 317,
        "bilingual_switch": {
            "ru_pairs_1based": "1..245",
            "de_pairs_1based": "246..317",
            "cue_pairs_1based": "241..245 (понемецки)",
            "unmapped_ru_pairs": sum(1 for p in prs6339[:RU_PAIRS] if key_ru.get(p, "?") == "?"),
            "unmapped_de_pairs_80": sum(1 for p in prs6339[RU_PAIRS:] if key_de80.get(p, "?") == "?"),
            "unmapped_de_pairs_90": sum(1 for p in prs6339[RU_PAIRS:] if key_de90.get(p, "?") == "?"),
        },
        "external_models": {
            "russian": "targets/swet1921/dvp.u32.gz + key.tsv + contacts.tsv",
            "german": "lang/cache/de-modern.o4.ns.npy + targets/swet1921_latin/key.tsv (and extended_key.tsv)",
        },
        "key_b2c": [int(x) for x in ORDER_052],
        "controls_basis": "strictly unmodified scan-direct CAW-WBH I.301.8.660/2 p. 15 (3 overstruck/faint digits masked as '?')",
        "full_wire_ru_dvp": {
            "pairs": "1..317",
            "score": round(sc_full_ru, 6),
            "improving_2opt_swaps": f"{imp_full}/{tot_swaps}",
            "random_key_5000": summarize_null(sc_full_ru, rk_full),
            "shuffled_ct_5000": summarize_null(sc_full_ru, sh_full),
            "sa_refit_20": {
                "restarts_per_null": 48,
                "steps_per_restart": 25000,
                **summarize_null(sc_full_ru, sa_n),
            },
        },
        "russian_body_dvp": {
            "pairs": "1..245",
            "score": round(sc_ru_body, 6),
            "improving_2opt_swaps": f"{imp_ru_body}/{tot_swaps}",
            "random_key_5000": summarize_null(sc_ru_body, rk_ru_body),
            "shuffled_ct_5000": summarize_null(sc_ru_body, sh_ru_body),
        },
        "german_tail_de4gram": {
            "pairs": "246..317",
            "score_80_cell": round(sc_de_tail80, 6),
            "score_90_cell_extended": round(sc_de_tail90, 6),
            "contrast_ru_dvp_score_on_tail": round(sc_tail_as_ru, 6),
            "random_key_5000": summarize_null(sc_de_tail80, rk_de),
            "shuffled_ct_5000": summarize_null(sc_de_tail80, sh_de),
            "key_redeal_5000": summarize_null(sc_de_tail80, kr_de),
        },
        "blind_confirmation_9107": {
            "catalogue_id": 9107,
            "dispatch": "Funkspruch Nr. 398 (19 May 1921, Berlin -> Moscow, Lutovinov/Stomonyakov)",
            "source": "CAW-WBH I.301.8.660/4 pp. 138-139 (oranchak 9107.txt)",
            "digits": 644,
            "pairs": 322,
            "unmapped_pairs": sum(1 for p in prs9107 if key_ru.get(p, "?") == "?"),
            "score": round(sc9107, 6),
            "improving_2opt_swaps": f"{imp_9107}/{tot_swaps}",
            "random_key_5000": summarize_null(sc9107, rk9107),
            "shuffled_ct_5000": summarize_null(sc9107, sh9107),
        },
        "plaintext_6339_ru": pt_ru,
        "plaintext_6339_de": pt_de80,
        "plaintext_9107_ru": pt9107,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("plaintext_")}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
