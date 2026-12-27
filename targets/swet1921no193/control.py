#!/usr/bin/env python3
"""Zero-leakage external statistical controls for Catalogue #11199 (swet1921no193, Order 071, w=20).

Evaluates Soviet 1921 SWET-Latin Funkspruch Nr. 193 (5 April 1921, scan-direct transcription of
CAW-WBH I.301.8.660/1 pp. 60-61, 486 payload digits / 243 pairs, preserving both handwritten
dashes 508-6 and 345-6 as missing digits) strictly against the frozen external German 4-gram
model lang/cache/de-modern.o4.ns.npy and the frozen 80-cell substitution table
targets/swet1921_latin/key.tsv (with comparison scores also logged for 90-cell extended_key.tsv
and +62=fi):
  - Ctrl 1a: 5,000 random w=20 column orders (frozen 80-cell table)
  - Ctrl 1b: 5,000 digit-shuffled ciphertexts under Order 071 (frozen 80-cell table)
  - Ctrl 1c: 5,000 length-preserving key-table redeals of the frozen 80-cell table
  - Ctrl 2 : 20 search-matched simulated-annealing refits (48 restarts x 25,000 steps)
             over w=20 column orders on independently shuffled ciphertexts
  - Blind cross-check 1: targets/swet1921/reserve.json N419 (M316-044-0824, 16 Aug 1921,
             SWET-Latin German, N=584 fill=1 with counter-localized 5+1 missing groups,
             5,000 random w=20 orders on both raw reserve.json and scan-resolved digits)
  - Blind cross-check 2: Catalogue #12696 (M316-043-1198, 16 Jul 1921, Nr 298 SWET-RU,
             320 intact digits of 488 declared, 5,000 random w=20 orders on 76 intact
             Russian pairs against frozen targets/swet1921/key.tsv).

Usage:
  python control.py [path/to/cyphersolver_repo]
"""
import csv
import json
import re
import sys
import time
from pathlib import Path
import numpy as np
from numba import njit, prange

ORDER_071 = np.array(
    [18, 1, 13, 2, 14, 15, 16, 8, 11, 5, 9, 19, 6, 7, 10, 12, 3, 17, 4, 0],
    dtype=np.int32,
)

C12696_GROUPS = (
    "26084 27120 19500 05199 13796 35191 04262 17287 92101 14616 66872 66182 "
    "93443 40441 00232 04897 25544 09946 92429 95218 81974 22320 01411 21039 "
    "08110 02959 43434 64244 18329 05432 43796 74889 96359 40954 95223 51551 "
    "13130 21141 12423 08484 65976 11582 33276 41342 52774 00596 53278 07636 "
    "91759 36996 11331 20254 77628 79064 72944 42551 86564 14377 30033 71854 "
    "44186 31417 92226 640?2 20205 801?6 22919"
)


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


def ctrl_1c_key_redeals(pairs_int: list[int], tbl80: dict[str, str], lp: np.ndarray, n_draws: int, seed: int):
    rng = np.random.default_rng(seed)
    by_len = {1: [], 2: [], 3: []}
    vals = [tbl80.get(f"{i:02d}", "?") for i in range(100)]
    for i, v in enumerate(vals):
        if v.isalpha() and len(v) in by_len:
            by_len[len(v)].append(i)
    z = np.array(pairs_int, dtype=np.int32)
    chars0, lens0 = make_char_table(tbl80)
    out = np.empty(n_draws, dtype=np.float64)
    for d in range(n_draws):
        perm = np.arange(100, dtype=np.int32)
        for _, idxs in by_len.items():
            if len(idxs) > 1:
                p_idx = rng.permutation(idxs)
                for a, b in zip(idxs, p_idx):
                    perm[a] = b
        tot = 0.0
        n_win = 0
        c0 = c1 = c2 = -1
        run = 0
        for raw_sg in z:
            if raw_sg < 0:
                run = 0
                continue
            sg = int(perm[raw_sg])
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


@njit(cache=True)
def score_ru_base_b2c(ct, b2c, ru_base):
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
    cnt = 0
    for i in range(m):
        d1 = grid[2 * i]
        d2 = grid[2 * i + 1]
        if d1 < 0 or d2 < 0:
            continue
        tot += ru_base[d1 * 10 + d2]
        cnt += 1
    return tot / max(1, cnt)


@njit(parallel=True, cache=True)
def ctrl_ru_1a(ct, w, ru_base, n_draws, seed0):
    out = np.empty(n_draws, dtype=np.float64)
    for d in prange(n_draws):
        np.random.seed(seed0 + d * 107)
        p = np.arange(w, dtype=np.int32)
        for i in range(w - 1, 0, -1):
            j = np.random.randint(0, i + 1)
            p[i], p[j] = p[j], p[i]
        out[d] = score_ru_base_b2c(ct, p, ru_base)
    return out


def load_11199_payload(tr_path: Path) -> str:
    txt = tr_path.read_text(encoding="utf-8")
    sec = txt.split("Verbatim Scan-Direct Ciphertext (CAW-WBH I.301.8.660/1 pp. 60-61):")[1]
    toks = " ".join(
        ln.split(":", 1)[1].strip()
        for ln in sec.splitlines()
        if re.match(r"^P\d+_L\d+:", ln)
    ).split()
    clean = [g.replace("-", "?") for g in toks if g not in ("000-5", "00050", "00075")]
    assert len(clean) == 103 and clean[0] == "73193"
    bg = clean[1:]
    raw = "".join(
        (g[:2] + g[3:]) if i < 10 else g
        for i, g in enumerate(bg)
        if i not in (len(bg) - 3, len(bg) - 2)
    )
    assert len(raw) == 490 and raw.endswith("0000")
    return raw[:486]


def invert_str(pay: str, order) -> str:
    w, n = len(order), len(pay)
    base, rem = divmod(n, w)
    cols = [""] * w
    pos = 0
    for col in order:
        L = base + (1 if col < rem else 0)
        cols[col] = pay[pos : pos + L]
        pos += L
    return "".join(cols[c][r] for r in range(base + 1) for c in range(w) if r < len(cols[c]))


def main():
    t0 = time.time()
    here = Path(__file__).resolve().parent
    repo = find_repo_dir()
    swet = repo / "targets" / "swet1921"
    lat = repo / "targets" / "swet1921_latin"
    lp = np.load(repo / "lang" / "cache" / "de-modern.o4.ns.npy").astype(np.float64)

    tbl80 = load_key_tsv(lat / "key.tsv")
    tbl90 = load_key_tsv(lat / "extended_key.tsv")
    tbl91 = dict(tbl90)
    tbl91["62"] = "fi"

    chars80, lens80 = make_char_table(tbl80)
    chars90, lens90 = make_char_table(tbl90)
    chars91, lens91 = make_char_table(tbl91)

    pay = load_11199_payload(here / "transcription.txt")
    ct = np.array([int(x) if x.isdigit() else -1 for x in pay], dtype=np.int32)

    s_dec = invert_str(pay, ORDER_071)
    prs = [s_dec[i : i + 2] for i in range(0, 486, 2)]
    prs_int = [int(p) if p.isdigit() else -1 for p in prs]

    pt80 = "".join("?" if not p.isdigit() else tbl80.get(p, "?") for p in prs)
    pt90 = "".join("?" if not p.isdigit() else tbl90.get(p, "?") for p in prs)
    pt91 = "".join("?" if not p.isdigit() else tbl91.get(p, "?") for p in prs)

    sc80 = float(score_de_b2c(ct, ORDER_071, chars80, lens80, lp))
    sc90 = float(score_de_b2c(ct, ORDER_071, chars90, lens90, lp))
    sc91 = float(score_de_b2c(ct, ORDER_071, chars91, lens91, lp))

    rk = ctrl_1a(ct, 20, chars80, lens80, lp, 5000, 1119901)
    sh = ctrl_1b(ct, ORDER_071, chars80, lens80, lp, 5000, 1119902)
    kr = ctrl_1c_key_redeals(prs_int, tbl80, lp, 5000, 1119903)
    sa_n = []
    rng = np.random.default_rng(1119904)
    for k in range(20):
        s = ct.copy()
        rng.shuffle(s)
        sa_n.append(sa_null(s, 20, chars80, lens80, lp, 48, 25000, 1119900 + k * 500))
    sa_n = np.array(sa_n)

    # Blind cross-check 1: reserve.json N419 (M316-044-0824)
    res_json = json.loads((swet / "reserve.json").read_text(encoding="utf-8"))
    g419_raw = res_json["N419"]["groups"].split()
    g419_scan = [
        g.replace("968?1", "96891").replace("3877?", "38775").replace("9?061", "98061")
        for g in g419_raw
    ]

    def build_n419(grps):
        b = grps[1:]
        return (
            "".join((g[:2] + g[3:]) if i < 10 else g for i, g in enumerate(b[:49]))
            + "".join(b[49:61]) + "?" * 25 + "".join(b[61:69])
            + "".join(b[69:81]) + "?" * 5 + "".join(b[81:93])
            + "".join(b[93:112]) + b[114][:4]
        )

    p419_raw = build_n419(g419_raw)
    p419_scan = build_n419(g419_scan)
    assert len(p419_raw) == 584 and len(p419_scan) == 584
    ct419_raw = np.array([int(x) if x.isdigit() else -1 for x in p419_raw], dtype=np.int32)
    ct419_scan = np.array([int(x) if x.isdigit() else -1 for x in p419_scan], dtype=np.int32)
    sc419_raw = float(score_de_b2c(ct419_raw, ORDER_071, chars80, lens80, lp))
    sc419_scan = float(score_de_b2c(ct419_scan, ORDER_071, chars80, lens80, lp))
    rk419_raw = ctrl_1a(ct419_raw, 20, chars80, lens80, lp, 5000, 4190711)
    rk419_scan = ctrl_1a(ct419_scan, 20, chars80, lens80, lp, 5000, 4190712)
    s419_dec = invert_str(p419_scan, ORDER_071)
    pt419_90 = "".join("_" if "?" in s419_dec[i : i + 2] else tbl90.get(s419_dec[i : i + 2], "?") for i in range(0, 584, 2))

    # Blind cross-check 2: Catalogue #12696 (M316-043-1198, SWET-RU)
    ru_counts = np.ones(100, dtype=np.float64)
    km_ru = {}
    for r in csv.DictReader((swet / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE):
        km_ru[r["pair"]] = r["text"]
        ru_counts[int(r["pair"])] = int(r["train_N"]) + 1.0
    h = ru_counts.reshape(10, 10)
    dp = (h.sum(0) + h.sum(1)) / (2 * ru_counts.sum())
    ru_base = np.log((ru_counts / ru_counts.sum()) / np.outer(dp, dp).ravel())

    f12696 = C12696_GROUPS.split()[1:]
    p12696 = "".join((f[:2] + f[3:]) if i < 10 else f for i, f in enumerate(f12696)) + "?" * (488 - 320)
    assert len(p12696) == 488
    ct12696 = np.array([int(x) if x.isdigit() else -1 for x in p12696], dtype=np.int32)
    sc12696 = float(score_ru_base_b2c(ct12696, ORDER_071, ru_base))
    rk12696 = ctrl_ru_1a(ct12696, 20, ru_base, 5000, 1269601)
    s12696_dec = invert_str(p12696, ORDER_071)
    intact_12696 = [s12696_dec[i : i + 2] for i in range(0, 488, 2) if "?" not in s12696_dec[i : i + 2]]
    unk_12696 = sum(1 for pr in intact_12696 if km_ru.get(pr, "?") == "?")

    out = {
        "catalogue_id": 11199,
        "target": "swet1921no193",
        "order": "071",
        "order_source": "Independently recovered ciphertext-only via Numba SA over w=14..34; David Oranchak (Issue #3005, Dec 2026) previously reported Order 071 on #11199 without a merged PR.",
        "width": 20,
        "digits": 486,
        "pairs": 243,
        "external_model": "lang/cache/de-modern.o4.ns.npy (order-4 German char LM, no spaces)",
        "key_b2c": [int(x) for x in ORDER_071],
        "observed_scores": {
            "frozen_80_cell": round(sc80, 6),
            "extended_90_cell": round(sc90, 6),
            "extended_plus_62fi": round(sc91, 6),
        },
        "unmapped_pairs": {
            "frozen_80_cell": sum(1 for p in prs if (not p.isdigit()) or tbl80.get(p, "?") == "?"),
            "extended_90_cell": sum(1 for p in prs if (not p.isdigit()) or tbl90.get(p, "?") == "?"),
            "extended_plus_62fi": sum(1 for p in prs if (not p.isdigit()) or tbl91.get(p, "?") == "?"),
        },
        "controls_basis": "strictly unmodified scan-direct CAW-WBH I.301.8.660/1 pp. 60-61 under frozen 80-cell targets/swet1921_latin/key.tsv against lang/cache/de-modern.o4.ns.npy",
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
        "blind_crosscheck_N419": {
            "wire": "targets/swet1921/reserve.json N419",
            "frame": "NARA M316-044-0824",
            "catalogue_id": 669,
            "date": "1921-08-16",
            "table": "frozen 80-cell targets/swet1921_latin/key.tsv",
            "payload_digits": 584,
            "fill": 1,
            "raw_reserve_score_80": round(sc419_raw, 6),
            "raw_reserve_random_key_5000": {
                "n": 5000,
                "mean": round(float(rk419_raw.mean()), 6),
                "std": round(float(rk419_raw.std()), 6),
                "max": round(float(rk419_raw.max()), 6),
                "exceed": int((rk419_raw >= sc419_raw).sum()),
                "z": round(float((sc419_raw - rk419_raw.mean()) / rk419_raw.std()), 2),
            },
            "scan_resolved_score_80": round(sc419_scan, 6),
            "scan_resolved_random_key_5000": {
                "n": 5000,
                "mean": round(float(rk419_scan.mean()), 6),
                "std": round(float(rk419_scan.std()), 6),
                "max": round(float(rk419_scan.max()), 6),
                "exceed": int((rk419_scan >= sc419_scan).sum()),
                "z": round(float((sc419_scan - rk419_scan.mean()) / rk419_scan.std()), 2),
            },
            "plaintext_90": pt419_90,
        },
        "blind_crosscheck_12696": {
            "catalogue_id": 12696,
            "frame": "NARA M316-043-1198",
            "date": "1921-07-16",
            "table": "frozen targets/swet1921/key.tsv (Russian)",
            "declared_digits": 488,
            "intact_digits": 320,
            "intact_pairs": len(intact_12696),
            "unknown_pairs": unk_12696,
            "mean_base_LLR": round(sc12696, 6),
            "random_key_5000": {
                "n": 5000,
                "mean": round(float(rk12696.mean()), 6),
                "std": round(float(rk12696.std()), 6),
                "max": round(float(rk12696.max()), 6),
                "exceed": int((rk12696 >= sc12696).sum()),
                "z": round(float((sc12696 - rk12696.mean()) / rk12696.std()), 2),
            },
        },
        "plaintext_80": pt80,
        "plaintext_90": pt90,
        "plaintext_91_plus_62fi": pt91,
        "elapsed_seconds": round(time.time() - t0, 2),
    }
    (here / "control_results.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                k: v
                for k, v in out.items()
                if not k.startswith("plaintext_")
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
