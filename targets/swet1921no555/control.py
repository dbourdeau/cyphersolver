#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #9154 (swet1921no555, Order 021, w=28).

Evaluates Soviet 1921 SWET-RU Funkspruch Nr. 555 (22 June 1921, CAW-WBH I.301.8.660/2 pp. 94-95
unmodified primary witness, 796 payload digits / 398 pairs) strictly against frozen external
targets/swet1921/{decimal.txt, key.tsv, contacts.tsv, dvp.u32.gz}:
  - Observed score on unmodified primary witness pp. 94-95 (+ transparent two-witness collation
    with pp. 99-100) and 2-opt optimality check (378 swaps)
  - Ctrl 1a: 5,000 random w=28 column orders
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 021
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
             over w=28 column orders on independently shuffled ciphertexts
  - Independent blind cross-checks on companion Catalogue #9008 (Nr. 642, 14 July 1921, 798 digits)
    and Catalogue #9098 (Nr. 179, 7 May 1921, 402 digits) with 5,000 random orders & 5,000 shuffled CTs each.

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
ORDER_021 = np.array(
    [13, 20, 27, 14, 2, 7, 3, 17, 19, 0, 26, 12, 23, 6, 16, 15, 4, 10, 18, 22, 25, 9, 11, 5, 21, 24, 1, 8],
    dtype=np.int32,
)
COUNTERS = {"00025", "00050", "00075", "00100", "00125", "00150", "00175"}
COLLATED_P100_SUBS = {"81681": "81631", "30240": "30324", "?2065": "72065"}

# Verbatim published companion ciphertexts (David Oranchak, swet_open/transcripts/9008.txt & 9098.txt)
COMPANION_9008_LINES = """
L01: 08046 49000 44500 72332 ?6412 27155 41211 30845
L02: 16114 53214 21800 36780 16411 71587 14082 04401 64833 52736 18726 0305? 42830
L03: 09805 7?089 64780 42505 00250 48035 ?1415 33589 25334 02314 04035 45?73 ?9563
L04: 41631 75906 16??5 42516 18825 64566 06195 88115 61010 18083 51316 96812 0102?
L05: 92411 08413 47187 23475 00050 11534 88891 45547 41983 7990? 88466 70339 494??
L06: 46080 59229 55919 23521 393?? 44380 73033 13474 45334 40103 54017 41171 12931
L07: 09402 23432 62034 01158 00075 ?1342 64244 24905 40090 71343 05915 54251 3119?
L08: 16065 14187 09120 83314 39002 41034 50131 29080 63006 11??1 99359 19927 3?490
L09: 88101 34467 31931 00100 90991 54087 83277 01314 47221 ???74 57120 99105 04405
L10: 18900 10243 31515 23863 14224 91603 14361 31696 ?7415 59503 45175 ?22?3 1530?
L11: 11063 22796 34607 00135 46307 51847 60027 26113 71201 ?0183 32648 ?7083 43534
L12: 10507 10763 ?2772 05512 07792 45383 40167 03?15 83423 44641 ?4419 28829 45010
L13: 57913 00594 03705 00150 29722 31805 90650 7181? 58827 08584 15401 ?0890 18910
L14: 44643 28400 74184 96698 2?741 74100
"""

COMPANION_9098_LINES = """
L01: 48624 71752 12832
L02: 12822 14101 04884 84126 87088 59200
L03: 82262 03711 28249 11100 64096 07133 99453
L04: 72484 50111 93607 12161 12030 14750 31125
L05: 56207 26266 22221 00025 20983 54346
L06: 78701 47216 33512 70755 74433 18853
L07: 21860 00049 51961 11860 63411 74033 41133
L08: 40374 18021 30194 03879 81900 29607
L09: 17498 17498 87411 29245 18090 00050
L10: 88067 79796 82532 20995 00458 28394
L11: 41911 85813 95980 13239 74356 04473
L12: 60140 92348 64437 13380 43278 42130
L13: 52103 24411 44302 80474 52739 20640
L14: 11130 00075 11489 49931 04696 8621
L15: 69190 53060 84389 94020 19421 22372
L16: 09000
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


def load_9154_clean(tr_path: Path, dec: dict[str, str]):
    txt = tr_path.read_text(encoding="utf-8")
    sec = txt.split("Verbatim Scan-Direct Primary Witness Ciphertext (CAW-WBH I.301.8.660/2 pp. 94-95):")[1]
    toks = [
        t
        for ln in sec.splitlines()
        if re.match(r"^L\d+:", ln)
        for t in ln.split(":", 1)[1].strip().split()
    ]
    assert len(toks) == 171
    clean = [g for g in toks if g not in COUNTERS]
    assert len(clean) == 165 and clean[0] == "68024" and clean[-1] == "6000"
    bg = clean[1:]
    early = "".join(g[2] for g in bg[:10])
    late = "".join(bg[-3:-1])
    lbl = lambda s: dec[s[:2]] + dec[s[2:4]] + s[4]
    assert lbl(early[:5]) == lbl(late[5:]) == "021" and lbl(early[5:]) == lbl(late[:5]) == "796"
    return clean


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

    # 1. Primary unmodified witness #9154 (pp. 94-95)
    clean_p = load_9154_clean(here / "transcription.txt", dec)
    pay_p = clean_to_payload(clean_p, 796)
    ct_p = np.array([int(x) if x.isdigit() else -1 for x in pay_p], dtype=np.int32)
    sc_p = float(score_b2c_ragged(ct_p, ORDER_021, tb))
    imp_p, tot_swaps = count_improving_2opt(ct_p, ORDER_021, tb)
    pt_p, unm_p = decode_str(pay_p, ORDER_021, key_map)

    # Two-witness archival collation with second copy pp. 99-100 (3 groups)
    clean_c = [COLLATED_P100_SUBS.get(g, g) for g in clean_p]
    pay_c = clean_to_payload(clean_c, 796)
    ct_c = np.array([int(x) if x.isdigit() else -1 for x in pay_c], dtype=np.int32)
    sc_c = float(score_b2c_ragged(ct_c, ORDER_021, tb))
    pt_c, unm_c = decode_str(pay_c, ORDER_021, key_map)

    # Controls strictly on unmodified primary witness pp. 94-95
    rk = ctrl_1a(ct_p, 28, tb, 5000, 915401)
    sh = ctrl_1b(ct_p, ORDER_021, tb, 5000, 915402)
    sa_n = []
    rng = np.random.default_rng(915403)
    for k in range(20):
        s = ct_p.copy()
        rng.shuffle(s)
        sa_n.append(sa_null(s, 28, tb, 48, 25000, 915400 + k * 500))
    sa_n = np.array(sa_n)

    # 2. Blind cross-check on companion #9008 (Nr. 642, 14 July 1921, ins=075+15)
    t08 = [g for ln in COMPANION_9008_LINES.strip().splitlines() for g in ln.split(":", 1)[1].split()]
    c08 = [g for g in t08 if g not in {"00250", "00050", "00075", "00100", "00135", "00150"}]
    c08 = c08[:90] + ["?????"] + c08[90:]
    pay08 = clean_to_payload(c08, 798)
    ct08 = np.array([int(x) if x.isdigit() else -1 for x in pay08], dtype=np.int32)
    sc08 = float(score_b2c_ragged(ct08, ORDER_021, tb))
    imp08, _ = count_improving_2opt(ct08, ORDER_021, tb)
    pt08, unm08 = decode_str(pay08, ORDER_021, key_map)
    rk08 = ctrl_1a(ct08, 28, tb, 5000, 900801)
    sh08 = ctrl_1b(ct08, ORDER_021, tb, 5000, 900802)

    # 3. Blind cross-check on companion #9098 (Nr. 179, 7 May 1921, drop duplicate 12832 & 17498, 8621->8621?)
    t98 = [g for ln in COMPANION_9098_LINES.strip().splitlines() for g in ln.split(":", 1)[1].split()]
    c98 = [g for g in t98 if g not in {"00025", "00050", "00075"}]
    c98.remove("12832")
    c98.remove("17498")
    c98 = ["8621?" if g == "8621" else g for g in c98]
    pay98 = clean_to_payload(c98, 402)
    ct98 = np.array([int(x) if x.isdigit() else -1 for x in pay98], dtype=np.int32)
    sc98 = float(score_b2c_ragged(ct98, ORDER_021, tb))
    imp98, _ = count_improving_2opt(ct98, ORDER_021, tb)
    pt98, unm98 = decode_str(pay98, ORDER_021, key_map)
    rk98 = ctrl_1a(ct98, 28, tb, 5000, 909801)
    sh98 = ctrl_1b(ct98, ORDER_021, tb, 5000, 909802)

    res = {
        "catalogue_id": 9154,
        "target": "swet1921no555",
        "order": "021",
        "unpublished_order": True,
        "width": 28,
        "digits": 796,
        "pairs": 398,
        "unmapped_primary_pp94_95": unm_p,
        "unmapped_collated_with_p100": unm_c,
        "external_model": "targets/swet1921/dvp.u32.gz + key.tsv + contacts.tsv",
        "key_b2c": [int(x) for x in ORDER_021],
        "controls_basis": "strictly unmodified primary witness CAW-WBH I.301.8.660/2 pp. 94-95 (?2065 preserved, zero cross-witness selection)",
        "score_primary_pp94_95": round(sc_p, 6),
        "score_collated_with_p100": round(sc_c, 6),
        "improving_2opt_swaps": f"{imp_p}/{tot_swaps}",
        "random_key_5000": summarize(sc_p, rk),
        "shuffled_ct_5000": summarize(sc_p, sh),
        "sa_refit_20": {
            "restarts_per_null": 48,
            "steps_per_restart": 25000,
            **summarize(sc_p, sa_n),
        },
        "blind_confirmation_9008": {
            "catalogue_id": 9008,
            "dispatch": "Funkspruch Nr. 642 (14 July 1921, Kopp -> Chicherin)",
            "source": "CAW-WBH I.301.8.660/3 pp. 38-39 (oranchak 9008.txt, 1 missing group masked ????? at index 90)",
            "digits": 798,
            "pairs": 399,
            "unmapped_pairs": unm08,
            "score": round(sc08, 6),
            "improving_2opt_swaps": f"{imp08}/{tot_swaps}",
            "random_key_5000": summarize(sc08, rk08),
            "shuffled_ct_5000": summarize(sc08, sh08),
        },
        "blind_confirmation_9098": {
            "catalogue_id": 9098,
            "dispatch": "Funkspruch Nr. 179 (7 May 1921, Karakhan -> Kopp)",
            "source": "CAW-WBH I.301.8.660/4 pp. 109-110 (oranchak 9098.txt, deduplicated 12832/17498, 8621?)",
            "digits": 402,
            "pairs": 201,
            "unmapped_pairs": unm98,
            "score": round(sc98, 6),
            "improving_2opt_swaps": f"{imp98}/{tot_swaps}",
            "random_key_5000": summarize(sc98, rk98),
            "shuffled_ct_5000": summarize(sc98, sh98),
        },
        "plaintext_primary_pp94_95": pt_p,
        "plaintext_collated_with_p100": pt_c,
        "plaintext_9008": pt08,
        "plaintext_9098": pt98,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps({k: v for k, v in res.items() if not k.startswith("plaintext_")}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
