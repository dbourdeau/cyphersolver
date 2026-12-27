#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #6487 (swet1921latin_no195, Order 061, w=21).

Evaluates Soviet 1921 English SWET-Latin Funkspruch Nr. 195 (11 May 1921, Moscow -> Berlin,
CAW-WBH I.301.8.660 part 4 PDF p. 129, Order 061, w=21, 152 payload digits / 76 dinomes)
strictly against the frozen external English 4-gram model lang/cache/en-modern.o4.ns.npy
and the frozen 80-cell table targets/swet1921_latin/key.tsv (with comparison metrics logged
for frozen 90-cell extended_key.tsv):
  - Ctrl 1a: 5,000 random w=21 column orders on #6487 (frozen 80-cell table)
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 061 (frozen 80-cell table)
  - Ctrl 1c: 5,000 length-preserving key-table redeals of frozen 80-cell table
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
             over w=21 column orders on shuffled #6487 ciphertexts
  - Blind cross-check on companion Russian wire #9109 (Berlin -> Moscow Nr. 396, 19 May 1921,
    L=378) under the exact same Order 061 against frozen targets/swet1921/ DVP 4-gram + contacts.
"""
import gzip
import json
import re
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

ORDER_061 = np.array(
    [1, 16, 15, 18, 9, 14, 5, 2, 0, 7, 12, 8, 13, 3, 6, 20, 17, 10, 19, 11, 4],
    dtype=np.int32,
)
W = 21
RU_ABC = "абвгдежзиклмнопрстуфхцчшщыьэюя"

# Verbatim companion wire #9109 (CAW-WBH I.301.8.660/4 p.140 & 660/5 p.1, Oranchak transcript 9109.txt)
WIRE_9109_GROUPS = (
    "48062 "
    "54694 86545 65768 42427 11101 19014 15499 99123 "
    "78724 98870 15083 32569 62596 52561 21453 "
    "72327 17372 63229 15616 06183 90723 65771 87910 "
    "15239 00025 22149 15400 14917 44800 00057 57916 "
    "16854 04291 95071 34021 84475 97040 82556 67545 "
    "13333 34058 57800 13294 23938 57547 94970 "
    "52530 577?0 03150 10910 00050 16294 14244 "
    "92874 53248 54017 57816 74666 312?0 02952 "
    "11411 14018 76350 59508 30222 57824 14839 "
    "85218 04455 54682 34025 05031 6?694 26985 "
    "20574 43105 00075 02783 58588 41325 40608 "
    "85841 54000"
).split()


def find_repo_dir() -> Path:
    here = Path(__file__).resolve().parent
    cands = [
        here.parent.parent,
        Path(r"C:\Users\drajo\.gemini\antigravity\scratch\cyphersolver_repo"),
    ]
    if len(sys.argv) > 1:
        cands.insert(0, Path(sys.argv[1]))
    for c in cands:
        if (c / "lang" / "cache" / "en-modern.o4.ns.npy").is_file() and (
            c / "targets" / "swet1921_latin" / "key.tsv"
        ).is_file():
            return c
    raise FileNotFoundError(
        "Could not locate cyphersolver_repo (need lang/cache/en-modern.o4.ns.npy and targets/swet1921_latin/key.tsv); pass its path as argv[1]."
    )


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


def build_ru_tb(swet_dir: Path):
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
    pairs = np.zeros((101, 101))
    pairs[:100, :100] = base + 0.66 * contact
    pairs[100, :100] = base

    def fold_word(v):
        if not v or v in ("?", ".", '"'):
            return ""
        out = ""
        for ch in v.lower():
            if ch == "ё": ch = "е"
            elif ch == "й": ch = "и"
            elif ch == "ъ": ch = "ь"
            if ch in RU_ABC:
                out += ch
        return out

    letters = [fold_word(key_map.get(f"{i:02d}", "")) for i in range(100)] + [""]
    contexts = [(x + y if y else "")[-3:] for x in letters for y in letters]
    prefixes = np.array([sum(RU_ABC.index(ch) * 30**i for i, ch in enumerate(reversed(s))) for s in contexts], dtype=np.int64)
    sizes = np.array(list(map(len, contexts)), dtype=np.int64)
    gain = np.zeros((101, 101, 101), dtype=float)
    for i, text in enumerate(letters[:100]):
        a2, size, value = prefixes.copy(), sizes.copy(), np.zeros(len(contexts))
        for ch in text:
            a2 = a2 * 30 + RU_ABC.index(ch)
            for j in range(4):
                mask = size == j
                value[mask] += np.log(prob[j + 1][a2[mask]])
            a2, size = a2 % 27000, np.minimum(size + 1, 3)
        gain[:, :, i] = np.clip(value - value[-1], -4.0, 3.5).reshape(101, 101)
    return (0.72 * pairs[None, :, :] + 0.97 * gain).astype(np.float32)


@njit(cache=True)
def score_en_b2c(ct, b2c, chars, lens, lp):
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


@njit(cache=True)
def score_ru_b2c(ct, b2c, tb):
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
def ctrl_1a_en(ct, w, chars, lens, lp, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 101)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        out[d] = score_en_b2c(ct, p, chars, lens, lp)
    return out


@njit(parallel=True, cache=True)
def ctrl_1b_en(ct, b2c, chars, lens, lp, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    n = ct.shape[0]
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 131)
        s = ct.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
        out[d] = score_en_b2c(s, b2c, chars, lens, lp)
    return out


@njit(parallel=True, cache=True)
def ctrl_ru_1ab(ct, b2c, tb, n_draws, seed0):
    w = b2c.shape[0]
    n = ct.shape[0]
    s1a = np.empty(n_draws, dtype=np.float64)
    s1b = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 137)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        s1a[d] = score_ru_b2c(ct, p, tb)
        s = ct.copy()
        for i in range(n - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            s[i], s[j] = s[j], s[i]
        s1b[d] = score_ru_b2c(s, b2c, tb)
    return s1a, s1b


@njit(parallel=True, cache=True)
def sa_null_en(ct, w, chars, lens, lp, n_restarts, n_steps, seed0):
    scores = np.empty(n_restarts, dtype=np.float64)
    for r in prange(n_restarts):
        np.random.seed(seed0 + r * 7919)
        cur = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            cur[i], cur[j] = cur[j], cur[i]
        cur_sc = score_en_b2c(ct, cur, chars, lens, lp)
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
            c_sc = score_en_b2c(ct, cand, chars, lens, lp)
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


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    lat = repo / "targets" / "swet1921_latin"
    swet = repo / "targets" / "swet1921"
    lp = np.load(repo / "lang" / "cache" / "en-modern.o4.ns.npy").astype(np.float64)

    tbl80 = load_key_tsv(lat / "key.tsv")
    tbl90 = load_key_tsv(lat / "extended_key.tsv")
    chars80, lens80 = make_char_table(tbl80)
    chars90, lens90 = make_char_table(tbl90)

    tr = (here / "transcription.txt").read_text(encoding="utf-8")
    sec = tr.split("Ciphertext groups:")[1].split("Signature:")[0]
    groups = re.findall(r"[0-9?]{5}", sec)
    body = [g for g in groups[1:] if g != "00025"]
    chunks = [(g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(body) if i not in (len(body) - 3, len(body) - 2)]
    raw = "".join(chunks)
    assert len(raw) == 155 and raw.endswith("000")
    payload = raw[:-3]
    ct = np.array([int(x) for x in payload], dtype=np.int32)

    base, rem = divmod(len(payload), W)
    cols = [""] * W
    pos = 0
    for col in ORDER_061:
        L = base + (1 if col < rem else 0)
        cols[col] = payload[pos : pos + L]
        pos += L
    s_dec = "".join(cols[c][r] for r in range(base + 1) for c in range(W) if r < len(cols[c]))
    prs = [s_dec[i : i + 2] for i in range(0, len(s_dec), 2)]
    prs_int = [int(p) for p in prs]

    pt80 = "".join(tbl80.get(p, "?") for p in prs)
    pt90 = "".join(tbl90.get(p, "?") for p in prs)

    sc80 = float(score_en_b2c(ct, ORDER_061, chars80, lens80, lp))
    sc90 = float(score_en_b2c(ct, ORDER_061, chars90, lens90, lp))
    print(f"Observed #6487 en-modern.o4.ns: frozen 80-cell={sc80:+.6f} | extended 90-cell={sc90:+.6f}", flush=True)

    c1a = ctrl_1a_en(ct, W, chars80, lens80, lp, 5000, 648701)
    c1b = ctrl_1b_en(ct, ORDER_061, chars80, lens80, lp, 5000, 648702)
    c1c = ctrl_1c_key_redeals(prs_int, tbl80, lp, 5000, 648703)
    print(f"Ctrl 1a (5,000 random w=21 keys)   : mean={c1a.mean():+.4f} sd={c1a.std():.4f} max={c1a.max():+.4f} ge={int((c1a>=sc80).sum())}/5000 z={(sc80-c1a.mean())/c1a.std():+.2f}", flush=True)
    print(f"Ctrl 1b (5,000 shuffled CTs)       : mean={c1b.mean():+.4f} sd={c1b.std():.4f} max={c1b.max():+.4f} ge={int((c1b>=sc80).sum())}/5000 z={(sc80-c1b.mean())/c1b.std():+.2f}", flush=True)
    print(f"Ctrl 1c (5,000 key redeals)        : mean={c1c.mean():+.4f} sd={c1c.std():.4f} max={c1c.max():+.4f} ge={int((c1c>=sc80).sum())}/5000 z={(sc80-c1c.mean())/c1c.std():+.2f}", flush=True)

    rng = np.random.default_rng(648704)
    sa_n = []
    for k in range(20):
        s = ct.copy()
        rng.shuffle(s)
        sa_n.append(sa_null_en(s, W, chars80, lens80, lp, 48, 25000, 648700 + k * 500))
    sa_n = np.array(sa_n)
    print(f"Ctrl 2  (20 SA refits 48x25,000)   : mean={sa_n.mean():+.4f} sd={sa_n.std():.4f} max={sa_n.max():+.4f} ge={int((sa_n>=sc80).sum())}/20 z={(sc80-sa_n.mean())/sa_n.std():+.2f}", flush=True)

    # Also run Ctrl 1a/1b/1c on extended 90-cell for transparent comparison
    c1a90 = ctrl_1a_en(ct, W, chars90, lens90, lp, 5000, 648711)
    c1b90 = ctrl_1b_en(ct, ORDER_061, chars90, lens90, lp, 5000, 648712)
    c1c90 = ctrl_1c_key_redeals(prs_int, tbl90, lp, 5000, 648713)
    print(f"Extended 90-cell Ctrl 1a/1b/1c     : z1a={(sc90-c1a90.mean())/c1a90.std():+.2f} ({int((c1a90>=sc90).sum())}/5000) | z1b={(sc90-c1b90.mean())/c1b90.std():+.2f} ({int((c1b90>=sc90).sum())}/5000) | z1c={(sc90-c1c90.mean())/c1c90.std():+.2f} ({int((c1c90>=sc90).sum())}/5000)", flush=True)

    # Russian blind cross-check on companion wire #9109 (L=378) under Order 061
    ru_tb = build_ru_tb(swet)
    body9 = [g for g in WIRE_9109_GROUPS[1:] if g not in ("00025", "00050", "00075")]
    raw9 = "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(body9) if i not in (len(body9) - 3, len(body9) - 2))
    pay9 = raw9[:378]
    ct9 = np.array([int(c) if c.isdigit() else -1 for c in pay9], dtype=np.int32)
    sc9 = float(score_ru_b2c(ct9, ORDER_061, ru_tb))
    ru1a, ru1b = ctrl_ru_1ab(ct9, ORDER_061, ru_tb, 5000, 910901)
    print(f"Blind RU cross-check #9109 (L=378) : sc={sc9:+.6f} | Ctrl 1a z={(sc9-ru1a.mean())/ru1a.std():+.2f} ({int((ru1a>=sc9).sum())}/5000) | Ctrl 1b z={(sc9-ru1b.mean())/ru1b.std():+.2f} ({int((ru1b>=sc9).sum())}/5000)", flush=True)

    res = {
        "catalogue_id": 6487,
        "target": "swet1921latin_no195",
        "order": "061",
        "width": W,
        "digits": 152,
        "pairs": 76,
        "external_model": "lang/cache/en-modern.o4.ns.npy (order-4 English char LM, no spaces)",
        "key_b2c": [int(x) for x in ORDER_061],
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
        "controls_comparison_extended_90_cell": {
            "random_key_5000": {
                "n": 5000, "mean": round(float(c1a90.mean()), 6), "sd": round(float(c1a90.std()), 6),
                "max": round(float(c1a90.max()), 6), "ge": int((c1a90 >= sc90).sum()),
                "z": round(float((sc90 - c1a90.mean()) / c1a90.std()), 2),
            },
            "shuffled_ct_5000": {
                "n": 5000, "mean": round(float(c1b90.mean()), 6), "sd": round(float(c1b90.std()), 6),
                "max": round(float(c1b90.max()), 6), "ge": int((c1b90 >= sc90).sum()),
                "z": round(float((sc90 - c1b90.mean()) / c1b90.std()), 2),
            },
            "key_redeal_5000": {
                "n": 5000, "mean": round(float(c1c90.mean()), 6), "sd": round(float(c1c90.std()), 6),
                "max": round(float(c1c90.max()), 6), "ge": int((c1c90 >= sc90).sum()),
                "z": round(float((sc90 - c1c90.mean()) / c1c90.std()), 2),
            },
        },
        "russian_blind_cross_check_9109": {
            "catalogue_id": 9109,
            "dispatch": "SWET-RU Nr. 396 (19 May 1921, Lutovinov Berlin -> Chicherin Moscow)",
            "length": 378,
            "model": "Frozen external targets/swet1921 PMI+contacts+DVP SSSR 4-gram",
            "observed_score": round(sc9, 6),
            "random_key_5000": {
                "n": 5000, "mean": round(float(ru1a.mean()), 6), "sd": round(float(ru1a.std()), 6),
                "max": round(float(ru1a.max()), 6), "ge": int((ru1a >= sc9).sum()),
                "z": round(float((sc9 - ru1a.mean()) / ru1a.std()), 2),
            },
            "shuffled_ct_5000": {
                "n": 5000, "mean": round(float(ru1b.mean()), 6), "sd": round(float(ru1b.std()), 6),
                "max": round(float(ru1b.max()), 6), "ge": int((ru1b >= sc9).sum()),
                "z": round(float((sc9 - ru1b.mean()) / ru1b.std()), 2),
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
