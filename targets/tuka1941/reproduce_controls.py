#!/usr/bin/env python3
"""Standalone Zero-Dependency Reproducible Diagnostics, Sibling Audit, Stolba Wiring Screen
& Equal-Effort Control Suite for Catalogue #5280 (`tuka1941`, reg. 28041, header K 14 183).

100% Python stdlib + relative bundled `transcription.txt` and `siblings_system_k.tsv` only.
CRLF-safe. Performs ZERO disk writes by default (`--out-json` optional).

Usage:
  python reproduce_controls.py            # default fast diagnostic + control summary (0 writes)
  python reproduce_controls.py --verify   # fast integrity & structural parity check (0 writes)
  python reproduce_controls.py --full     # full n_ctrl=20 equal-effort suite across all models (0 writes)
  python reproduce_controls.py --full --out-json results.json
"""
from __future__ import annotations

import argparse
import base64
import collections
import json
import math
import pathlib
import random
import re
import zlib

HERE = pathlib.Path(__file__).resolve().parent
ALPHA26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ALPHA25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"  # Stolba 25-letter W-less hardware alphabet
A26 = {c: i for i, c in enumerate(ALPHA26)}
A25 = {c: i for i, c in enumerate(ALPHA25)}
KRYHA_WHEEL_39 = [3, 2, 3, 1, 2, 3, 1, 2, 2, 4, 1, 3, 2, 1, 3, 2, 4]

# Published 25-letter Stolba wirings (Antal & Zajac, Cryptologia 2021/2023; Crypto Museum)
STOLBA_WIRINGS = {
    "R1": "ZYGCNRPKBUEFLHDTJXIMOQSAV",
    "R2": "RXUJPMNFKVCEBTLDGOHYQIAZS",
    "R3": "ULSXVPKTDGIBFJCEHMYNAZOQR",
    "R4": "OIZPFKDMSQNJCURXBAVLGTYEH",
    "R5": "JGDNKHECTAQSZVILOYPUXRMFB",
    "R6": "NPRKGVIMEZHCOYXASBLDFJTUQ",
    "R7": "BCOLRPZVATJHUXQFDIMSYEGKN",
    "R8": "HZKROAMPFDTXSLECYVNIGBUQJ",
    "R9": "TANVZQOIPYGDHSUJLCFXBKREM",
    "ED1": "DQKIGLORVUYBXTZCAJFMSNHEP",
    "ED2": "UZGTFREASYXDCVBNMQLKJHPOI",
}

LM_B64 = 'eNp1eVvQJEd15j54I/YJ+4UgAr8hHoggYgMH++TYl9NVR9NZlZWnNjMrY6r+63T/3dOX6cvf/63nn/lvM//MSJqRZnRB6I6QQBJIQghhWBsEkpEsAVohOXbFxRgBXsBhLrvgXb9sbHi/0vt2RFZnZZ48ec7Jc8165oU3/vbo8tWnbn3tb/7ra+8++a1/8+b3f/jEj51yr/zk6vNPfe9jS5ffuP3hb89f/e3Sx373mflbd37sYz+//LNyUv4iz//lf5Q/+szwte9e/dC5Zx/5zMUPfeiuox89ef/tP2+cOv+j/c9+56Gf/8/P3fTyV49ff+Gmm/7i9S98+Wtvbz1w/fUL73ztjf/yT59/5d+99bOXnnjp5uP8r3//2ANf/OmTD1z4zYUHnnngzl8+1v7GY2+//UD7Qrv9+2v7y/+wfO3eX15bfvIvnvuH5eV3n97/b/vXlt/c/8lnn3ny62d797y4+fnvf+kr//fFP3vrtS+8/GL+Z88+87NP//QbPz264+ojt7z+2td/8PR/ft/j//07T736vux9X/vJK8/+5R/usI+9ePDVB158842/+vgLP3zsx69+/OMff/5X12/c9Ys/b7bvXzl46cGn/vmeP3393rffffTP//Tdg3+5fnz1Jyc2rv7iylfvue/V3z/+wbMvP/3KUx/84JOP/uqlFz77h9bejV8+8MSnnn3tB9/48MMvf/a7z334Pz30uX/eef6R3124q/ur0RPDnU/98LY/mfzom185OPEn7xx98rsvv71w4+pj3S9/753v/80nvvZv3/n+l776u96H1St/Fy6eeC18JLx64sw3uw/868WP/Oujd77Q/chHLoWX/7+//3X3Ew/9urzv4j/OHz5+7K9+c8/7Oy8+8/XP/4f3f/XTf3vv/dsvtf6je+v07352z7OvvfTHNx79Py984d//8fH5Xx4dXvj7KLrx2zPPPrT7rd/c+/53v37jjZdb73/++re+++YP9rdv+eLlV7717Tff/uw7N33v775z/dWbTt/0zu//8qFHfv2B+Mr39j77+NOv//TZD7z2xt2fvjf+wI+f/993PX/Xu3fd9fxv0e5656278Hv++edfuuuul968cePGazduPPfr5/B787lf33juxu9ffA6DN/76pX/6+p0H57506yOv3/2Tb3/5rY9+5R+/+el3+knyyh+eufjazz968jO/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'
HO_B64 = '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'
U26 = [1111, 204, 332, 322, 844, 32, 38, 199, 666, 185, 431, 446, 312, 638, 941, 267, 0, 531, 661, 521, 322, 499, 5, 6, 240, 246]


def load_lm():
    raw = zlib.decompress(base64.b64decode(LM_B64))
    bi = list(raw[:676])
    pos = 676
    n3 = int.from_bytes(raw[pos:pos+2], "big"); pos += 2
    tri = {}
    for _ in range(n3):
        g = raw[pos:pos+3].decode("ascii"); sc = raw[pos+3]; pos += 4
        tri[g] = sc
    n4 = int.from_bytes(raw[pos:pos+2], "big"); pos += 2
    quad = {}
    for _ in range(n4):
        g = raw[pos:pos+4].decode("ascii"); sc = raw[pos+4]; pos += 5
        quad[g] = sc
    ho = zlib.decompress(base64.b64decode(HO_B64)).decode("ascii")
    tot = sum(max(u, 1) for u in U26)
    f26 = [max(u, 1) / tot for u in U26]
    u25 = [max(U26[A26[c]], 1) for c in ALPHA25]
    t25 = sum(u25)
    f25 = [u / t25 for u in u25]
    return bi, tri, quad, ho, f26, f25


def score_sk(text: str, bi: list[int], tri: dict[str, int], quad: dict[str, int]) -> float:
    n = len(text)
    if n < 4:
        return 0.0
    idx = [A26[c] for c in text]
    s2 = 0
    for i in range(n - 1):
        s2 += bi[idx[i] * 26 + idx[i + 1]]
    s3 = 0
    for i in range(n - 2):
        s3 += tri.get(text[i:i+3], 0)
    s4 = 0
    for i in range(n - 3):
        s4 += quad.get(text[i:i+4], 0)
    return (s2 / (n - 1)) * 0.45 + (s3 / (n - 2)) * 0.85 + (s4 / (n - 3)) * 1.15


def score_bi_fast(idx: list[int], bi: list[int]) -> int:
    s = 0
    prev = idx[0]
    for cur in idx[1:]:
        s += bi[prev * 26 + cur]
        prev = cur
    return s


def load_transcription(path: pathlib.Path) -> str:
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    lines = [ln.strip() for ln in raw.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    return re.sub(r"[^A-Z]", "", "".join(lines).upper())


def ic1(s: str) -> float:
    n = len(s)
    c = collections.Counter(s)
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def ic2(s: str) -> float:
    n = len(s) // 2
    c = collections.Counter(s[2*i:2*i+2] for i in range(n))
    return sum(v * (v - 1) for v in c.values()) / (n * (n - 1)) if n > 1 else 0.0


def h1(s: str) -> float:
    n = len(s)
    c = collections.Counter(s)
    return -sum((v / n) * math.log2(v / n) for v in c.values()) if n else 0.0


def chi2_unif(s: str, alpha: str) -> float:
    n = len(s)
    exp = n / len(alpha)
    c = collections.Counter(s)
    return sum((c[ch] - exp) ** 2 / exp for ch in alpha)


def chi2_slovak(s: str, alpha: str, freqs: list[float]) -> float:
    n = len(s)
    c = collections.Counter(s)
    return sum((c[ch] - n * freqs[i]) ** 2 / (n * freqs[i] + 1e-6) for i, ch in enumerate(alpha))


def top_autocorr(s: str, max_lag: int = 40, k: int = 3) -> list[list]:
    n = len(s)
    lags = []
    for lag in range(1, min(max_lag + 1, n)):
        hits = sum(1 for i in range(n - lag) if s[i] == s[i + lag])
        lags.append([lag, hits, round(hits / (n - lag), 4)])
    lags.sort(key=lambda t: t[2], reverse=True)
    return lags[:k]


def char_acc(a: str, b: str) -> float:
    return sum(1 for x, y in zip(a, b) if x == y) / max(1, len(a))


def mean_sd(vals: list[float]) -> tuple[float, float]:
    m = sum(vals) / len(vals)
    sd = math.sqrt(sum((x - m) ** 2 for x in vals) / len(vals))
    return m, sd


def solve_mono(ct: str, alpha: str, freqs: list[float], bi: list[int], tri: dict[str, int], quad: dict[str, int],
               rng: random.Random, restarts: int = 10, steps: int = 2000, top_k: int = 4) -> tuple[float, str]:
    M = len(alpha)
    amap = {c: i for i, c in enumerate(alpha)}
    a26_map = [A26[c] for c in alpha]
    ct_i = [amap[c] for c in ct]
    c_order = [i for i, _ in sorted(enumerate([ct_i.count(j) for j in range(M)]), key=lambda t: t[1], reverse=True)]
    p_order = [i for i, _ in sorted(enumerate(freqs), key=lambda t: t[1], reverse=True)]
    seed_perm = [0] * M
    for ci, pi in zip(c_order, p_order):
        seed_perm[ci] = pi

    cands = []
    for r in range(restarts):
        perm = seed_perm[:] if r == 0 else list(range(M))
        if r > 0:
            rng.shuffle(perm)
        p26 = [a26_map[x] for x in perm]
        cur = score_bi_fast([p26[x] for x in ct_i], bi)
        b_cur, b_perm = cur, perm[:]
        for st in range(steps):
            T = 45.0 * ((1.5 / 45.0) ** (st / steps))
            a, b = rng.sample(range(M), 2)
            perm[a], perm[b] = perm[b], perm[a]
            p26[a], p26[b] = p26[b], p26[a]
            s2 = score_bi_fast([p26[x] for x in ct_i], bi)
            if s2 >= cur or rng.random() < math.exp((s2 - cur) / T):
                cur = s2
                if cur > b_cur:
                    b_cur, b_perm = cur, perm[:]
            else:
                perm[a], perm[b] = perm[b], perm[a]
                p26[a], p26[b] = p26[b], p26[a]
        cands.append((b_cur, b_perm))

    cands.sort(key=lambda t: t[0], reverse=True)
    best_s, best_pt = -1e9, ""
    pol_steps = max(250, steps // 4)
    for _, init_p in cands[:top_k]:
        perm = init_p[:]
        pt = "".join(alpha[perm[x]] for x in ct_i)
        cur = score_sk(pt, bi, tri, quad)
        for st in range(pol_steps):
            T = 4.0 * ((0.05 / 4.0) ** (st / pol_steps))
            a, b = rng.sample(range(M), 2)
            perm[a], perm[b] = perm[b], perm[a]
            pt2 = "".join(alpha[perm[x]] for x in ct_i)
            s2 = score_sk(pt2, bi, tri, quad)
            if s2 >= cur or rng.random() < math.exp((s2 - cur) / T):
                cur = s2
            else:
                perm[a], perm[b] = perm[b], perm[a]
        improved = True
        while improved:
            improved = False
            for a in range(M):
                for b in range(a + 1, M):
                    perm[a], perm[b] = perm[b], perm[a]
                    s2 = score_sk("".join(alpha[perm[x]] for x in ct_i), bi, tri, quad)
                    if s2 > cur + 1e-9:
                        cur = s2; improved = True
                    else:
                        perm[a], perm[b] = perm[b], perm[a]
        pt = "".join(alpha[perm[x]] for x in ct_i)
        if cur > best_s:
            best_s, best_pt = cur, pt
    return best_s, best_pt


def col_decrypt(ct: str, order: list[int]) -> str:
    w = len(order)
    n = len(ct)
    base, rem = divmod(n, w)
    cols = {}
    pos = 0
    for c_idx in order:
        clen = base + (1 if c_idx < rem else 0)
        cols[c_idx] = ct[pos:pos+clen]
        pos += clen
    out = []
    for row in range(base + (1 if rem else 0)):
        for c_idx in range(w):
            if row < len(cols[c_idx]):
                out.append(cols[c_idx][row])
    return "".join(out)


def solve_columnar(ct: str, bi: list[int], tri: dict[str, int], quad: dict[str, int],
                   rng: random.Random, widths: tuple[int, ...] = tuple(range(7, 17)), steps: int = 350) -> tuple[float, int, str]:
    best = (-1e9, 0, "")
    for w in widths:
        order = list(range(w))
        rng.shuffle(order)
        pt = col_decrypt(ct, order)
        cur = score_sk(pt, bi, tri, quad)
        if cur > best[0]:
            best = (cur, w, pt)
        for st in range(steps):
            T = 8.0 * (1.0 - st / steps) + 0.1
            a, b = rng.sample(range(w), 2)
            order[a], order[b] = order[b], order[a]
            pt2 = col_decrypt(ct, order)
            s2 = score_sk(pt2, bi, tri, quad)
            if s2 >= cur or rng.random() < math.exp((s2 - cur) / T):
                cur = s2
                if cur > best[0]:
                    best = (cur, w, pt2)
            else:
                order[a], order[b] = order[b], order[a]
    return best


def best_periodic_mod(ct: str, period: int, mode: str, alpha: str, freqs: list[float]) -> str:
    M = len(alpha)
    amap = {c: i for i, c in enumerate(alpha)}
    key = []
    for col in range(period):
        sl = [amap[ct[i]] for i in range(col, len(ct), period)]
        n = len(sl)
        bk, bc = 0, 1e18
        for k in range(M):
            cnt = [0] * M
            for c in sl:
                v = (c - k) % M if mode == "vig" else (k - c) % M if mode == "beau" else (c + k) % M
                cnt[v] += 1
            chi = sum(((cnt[j] / n) - freqs[j]) ** 2 / (freqs[j] + 1e-6) for j in range(M))
            if chi < bc:
                bc, bk = chi, k
        key.append(bk)
    out = []
    for i, ch in enumerate(ct):
        c = amap[ch]; k = key[i % period]
        v = (c - k) % M if mode == "vig" else (k - c) % M if mode == "beau" else (c + k) % M
        out.append(alpha[v])
    return "".join(out)


def autokey_dec_idx(ct_i: list[int], primer: list[int], mode: str, M: int, a26_map: list[int]) -> list[int]:
    key = list(primer)
    out = []
    for i, c in enumerate(ct_i):
        k = key[i]
        if mode == "pt_vig":
            p = (c - k) % M; key.append(p)
        elif mode == "ct_vig":
            p = (c - k) % M; key.append(c)
        elif mode == "pt_beau":
            p = (k - c) % M; key.append(p)
        else:
            p = (k - c) % M; key.append(c)
        out.append(a26_map[p])
    return out


def solve_autokey(ct: str, alpha: str, bi: list[int], tri: dict[str, int], quad: dict[str, int],
                  rng: random.Random, max_len: int = 12, iters: int = 25) -> tuple[float, int, str, str]:
    M = len(alpha)
    amap = {c: i for i, c in enumerate(alpha)}
    a26_map = [A26[c] for c in alpha]
    ct_i = [amap[c] for c in ct]
    best = (-1e9, 0, "", "")
    for mode in ("pt_vig", "ct_vig", "pt_beau", "ct_beau"):
        for plen in range(1, max_len + 1):
            pr = [rng.randrange(M) for _ in range(plen)]
            cur = score_bi_fast(autokey_dec_idx(ct_i, pr, mode, M, a26_map), bi)
            for _ in range(iters):
                idx = rng.randrange(plen)
                best_v, best_sc = pr[idx], cur
                for v in range(M):
                    pr[idx] = v
                    sc = score_bi_fast(autokey_dec_idx(ct_i, pr, mode, M, a26_map), bi)
                    if sc > best_sc:
                        best_sc, best_v = sc, v
                pr[idx] = best_v; cur = best_sc
            pt = "".join(ALPHA26[x] for x in autokey_dec_idx(ct_i, pr, mode, M, a26_map))
            fsc = score_sk(pt, bi, tri, quad)
            if fsc > best[0]:
                best = (fsc, plen, mode, pt)
    return best


def solve_progressive(ct: str, alpha: str, bi: list[int], tri: dict[str, int], quad: dict[str, int]) -> tuple[float, int, int, str]:
    M = len(alpha)
    amap = {c: i for i, c in enumerate(alpha)}
    best = (-1e9, 0, 0, "")
    for unit in (1, 5):
        for step in range(1, M):
            for base_k in range(M):
                pt = "".join(alpha[(amap[ct[i]] - (base_k + step * (i // unit))) % M] for i in range(len(ct)))
                sc = score_sk(pt, bi, tri, quad)
                if sc > best[0]:
                    best = (sc, unit, step, pt)
    return best


def kryha_unshift(ct: str, start_sec: int, alpha: str) -> str:
    M = len(alpha)
    amap = {c: i for i, c in enumerate(alpha)}
    pos = 0
    L = len(KRYHA_WHEEL_39)
    out = []
    for i, ch in enumerate(ct):
        pos = (pos + KRYHA_WHEEL_39[(start_sec + i) % L]) % M
        out.append(alpha[(amap[ch] - pos) % M])
    return "".join(out)


def solve_straight_stator_kryha(ct: str, alpha: str, freqs: list[float], bi: list[int], tri: dict[str, int],
                                quad: dict[str, int], rng: random.Random, restarts: int = 2, steps: int = 600) -> tuple[float, int, str]:
    best = (-1e9, 0, "")
    for sec in range(17):
        unsh = kryha_unshift(ct, sec, alpha)
        sc, pt = solve_mono(unsh, alpha, freqs, bi, tri, quad, rng, restarts=restarts, steps=steps, top_k=1)
        if sc > best[0]:
            best = (sc, sec, pt)
    return best


def audit_siblings(path: pathlib.Path) -> dict:
    rows = []
    for ln in path.read_text(encoding="utf-8").replace("\r\n", "\n").splitlines()[1:]:
        if not ln.strip():
            continue
        cid, reg, dt, rt, hdr, st, ct = ln.split("\t")
        h6 = ct[:6]
        rows.append({
            "cat_id": int(cid), "reg_no": reg, "date": dt, "header": hdr,
            "stated_len": int(st), "actual_len": len(ct), "diff": len(ct) - int(st),
            "w_count": ct.count("W"), "head6": h6,
            "doublets": [h6[0] == h6[3], h6[1] == h6[4], h6[2] == h6[5]],
            "ct": ct,
        })
    pooled = "".join(r["ct"] for r in rows)
    n_tot = len(pooled)
    w_tot = pooled.count("W")
    dates = [r["date"] for r in rows]
    heads = [r["head6"] for r in rows]
    # Max pairwise index-aligned coincidence across all 28 pairs
    max_coinc = 0.0
    max_pair = []
    for i in range(len(rows)):
        for j in range(i + 1, len(rows)):
            a, b = rows[i]["ct"], rows[j]["ct"]
            L = min(len(a), len(b))
            rate = sum(1 for k in range(L) if a[k] == b[k]) / L
            if rate > max_coinc:
                max_coinc = rate
                max_pair = [rows[i]["cat_id"], rows[j]["cat_id"], L]
    return {
        "n_telegrams": len(rows),
        "siblings_exact_header": sum(1 for r in rows if r["cat_id"] != 5280 and r["diff"] == 0),
        "siblings_total": sum(1 for r in rows if r["cat_id"] != 5280),
        "pooled_letters": n_tot,
        "pooled_w_count": w_tot,
        "p_zero_w_if_26": float(f"{(25.0 / 26.0) ** n_tot:.3e}"),
        "pooled_ic1": round(ic1(pooled), 5),
        "pooled_chi2_unif_25": round(chi2_unif(pooled, ALPHA25), 2),
        "same_day_pairs": len(dates) - len(set(dates)),
        "repeated_head6": len(heads) - len(set(heads)),
        "max_pairwise_coincidence": round(max_coinc, 4),
        "max_pairwise_pair": max_pair,
        "rows": [{k: v for k, v in r.items() if k != "ct"} for r in rows],
    }


def stolba_wiring_screen(ct: str, bi: list[int], tri: dict[str, int], quad: dict[str, int],
                         rng: random.Random, n_ctrl: int) -> dict:
    # Verify all 11 published wirings are valid bijections on ALPHA25
    bijections_ok = all(len(w) == 25 and set(w) == set(ALPHA25) for w in STOLBA_WIRINGS.values())
    assert bijections_ok, "Invalid Stolba wiring bijection"
    r_idx = {k: [A25[c] for c in v] for k, v in STOLBA_WIRINGS.items()}
    ed1 = r_idx["ED1"]; ed2 = r_idx["ED2"]
    rotors = [r_idx[f"R{i}"] for i in range(1, 7)]

    def dec_state(ct_i: list[int], offs: list[int], step_r1: bool) -> str:
        out = []
        o0 = offs[0]
        for t, c in enumerate(ct_i):
            x = ed1[c]
            cur0 = (o0 + t) % 25 if step_r1 else o0
            x = (rotors[0][(x + cur0) % 25] - cur0) % 25
            for r_k in range(1, 6):
                ok = offs[r_k]
                x = (rotors[r_k][(x + ok) % 25] - ok) % 25
            out.append(ALPHA25[ed2[x]])
        return "".join(out)

    def eval_screen(s: str) -> tuple[float, float]:
        ci = [A25[c] for c in s]
        best_stat = -1e9
        for _ in range(200):
            offs = [rng.randrange(25) for _ in range(6)]
            sc = score_sk(dec_state(ci, offs, False), bi, tri, quad)
            if sc > best_stat:
                best_stat = sc
        best_odom = -1e9
        for _ in range(20):
            base = [rng.randrange(25) for _ in range(6)]
            for o0 in range(25):
                base[0] = o0
                sc = score_sk(dec_state(ci, base, True), bi, tri, quad)
                if sc > best_odom:
                    best_odom = sc
        return best_stat, best_odom

    r_stat, r_odom = eval_screen(ct)
    sh_stat, sh_odom = [], []
    N = len(ct)
    for _ in range(n_ctrl):
        st, od = eval_screen("".join(rng.sample(ct, N)))
        sh_stat.append(st); sh_odom.append(od)
    ms, sds = mean_sd(sh_stat)
    mo, sdo = mean_sd(sh_odom)
    return {
        "bijections_verified": 11,
        "static_200_real": round(r_stat, 2), "static_shuf_mean": round(ms, 2), "static_shuf_sd": round(sds, 2),
        "static_z": round((r_stat - ms) / (sds or 1e-6), 2),
        "r1_odometer_500_real": round(r_odom, 2), "odometer_shuf_mean": round(mo, 2), "odometer_shuf_sd": round(sdo, 2),
        "odometer_z": round((r_odom - mo) / (sdo or 1e-6), 2),
    }


def run_suite(full_mode: bool = False) -> dict:
    full = load_transcription(HERE / "transcription.txt")
    bi, tri, quad, ho_raw, f26, f25 = load_lm()
    ho25 = ho_raw.replace("W", "V")
    rng = random.Random(5280)

    slices = {
        "S_188_full": full,
        "S_182_drop_head6": full[6:],
        "S_183_drop_g1": full[5:],
        "S_185_drop_tail3": full[:-3],
        "S_185_drop_head3": full[3:],
        "S_179_drop_head6_tail3": full[6:-3],
        "S_180_drop_g1_tail3": full[5:-3],
    }
    diag = {}
    for name, s in slices.items():
        c = collections.Counter(s)
        diag[name] = {
            "len": len(s), "distinct": len(c), "missing": sorted(set(ALPHA26) - set(c)),
            "ic1": round(ic1(s), 5), "ic2": round(ic2(s), 5), "H1": round(h1(s), 4),
            "chi2_unif_25": round(chi2_unif(s, ALPHA25), 2),
            "chi2_unif_26": round(chi2_unif(s, ALPHA26), 2),
            "chi2_sk_25": round(chi2_slovak(s, ALPHA25, f25), 2),
            "x_x": sum(1 for i in range(len(s) - 2) if s[i] == s[i + 2]),
            "top_lags": top_autocorr(s, 40, 3),
        }

    pos5 = {}
    for p in range(5):
        sub = full[p::5]
        v = sum(1 for ch in sub if ch in "AEIOUY")
        pos5[f"pos_{p+1}"] = {"n": len(sub), "ic1": round(ic1(sub), 5), "vowel_share": round(v / len(sub), 3)}

    n_ctrl = 20 if full_mode else 4
    ct = slices["S_182_drop_head6"]
    N = len(ct)

    # Model 1: Slovak Hand Cipher C (Monoalphabetic fwd & rev, mod25 & mod26) - STRICT EQUAL EFFORT
    m1_res = {}
    for tag, alpha, freqs, ho_src in (("mod25", ALPHA25, f25, ho25), ("mod26", ALPHA26, f26, ho_raw)):
        r_fwd, _ = solve_mono(ct, alpha, freqs, bi, tri, quad, rng, restarts=10, steps=2000, top_k=4)
        r_rev, _ = solve_mono(ct[::-1], alpha, freqs, bi, tri, quad, rng, restarts=10, steps=2000, top_k=4)
        sh = [solve_mono("".join(rng.sample(ct, N)), alpha, freqs, bi, tri, quad, rng, restarts=10, steps=2000, top_k=4)[0] for _ in range(n_ctrl)]
        ms, sds = mean_sd(sh)
        syn_acc = []
        M = len(alpha); amap = {c: i for i, c in enumerate(alpha)}
        for i in range(n_ctrl):
            off = (i * 233) % (len(ho_src) - N)
            pt = ho_src[off:off+N]
            perm = list(range(M)); rng.shuffle(perm)
            syn_ct = "".join(alpha[perm[amap[c]]] for c in pt)
            _, dec = solve_mono(syn_ct, alpha, freqs, bi, tri, quad, rng, restarts=10, steps=2000, top_k=4)
            syn_acc.append(char_acc(pt, dec))
        m1_res[tag] = {
            "real_fwd": round(r_fwd, 2), "real_rev": round(r_rev, 2),
            "shuf_mean": round(ms, 2), "shuf_sd": round(sds, 2),
            "z_fwd": round((r_fwd - ms) / (sds or 1e-6), 2), "z_rev": round((r_rev - ms) / (sds or 1e-6), 2),
            "syn_pass80": sum(1 for a in syn_acc if a >= 0.80), "syn_n": n_ctrl,
            "syn_mean_acc": round(sum(syn_acc) / len(syn_acc), 3), "syn_max_acc": round(max(syn_acc), 3),
        }

    # Model 2: Transposition (unigram chi2 vs Slovak + single columnar widths 7..16) - STRICT EQUAL EFFORT
    col_r, col_w, _ = solve_columnar(ct, bi, tri, quad, rng)
    col_sh = [solve_columnar("".join(rng.sample(ct, N)), bi, tri, quad, rng)[0] for _ in range(n_ctrl)]
    mc, sdc = mean_sd(col_sh)
    col_syn = []
    for i in range(n_ctrl):
        off = (i * 211) % (len(ho25) - N)
        pt = ho25[off:off+N]
        w = 8 + (i % 5)
        order = list(range(w)); rng.shuffle(order)
        cols = ["".join(pt[r] for r in range(c, N, w)) for c in range(w)]
        syn_ct = "".join(cols[c] for c in order)
        _, _, dec = solve_columnar(syn_ct, bi, tri, quad, rng, widths=(w,))
        col_syn.append(char_acc(pt, dec))
    m2_res = {
        "real_chi2_sk_25": diag["S_182_drop_head6"]["chi2_sk_25"],
        "real_score": round(col_r, 2), "best_width": col_w,
        "shuf_mean": round(mc, 2), "shuf_sd": round(sdc, 2),
        "real_z": round((col_r - mc) / (sdc or 1e-6), 2),
        "syn_pass80": sum(1 for a in col_syn if a >= 0.80), "syn_n": n_ctrl,
        "syn_mean_acc": round(sum(col_syn) / len(col_syn), 3),
    }

    # Model 3: Periodic Vig/Beau/VarBeau p=1..25 (mod25 & mod26) - ALL 3 MODES ON BOTH REAL & SHUFFLED
    m3_res = {}
    for tag, alpha, freqs, ho_src in (("mod25", ALPHA25, f25, ho25), ("mod26", ALPHA26, f26, ho_raw)):
        best_r = max((score_sk(best_periodic_mod(ct, p, md, alpha, freqs), bi, tri, quad), p, md)
                     for md in ("vig", "beau", "varbeau") for p in range(1, 26))
        sh_max = [max(score_sk(best_periodic_mod("".join(rng.sample(ct, N)), p, md, alpha, freqs), bi, tri, quad)
                      for md in ("vig", "beau", "varbeau") for p in range(1, 26)) for _ in range(n_ctrl)]
        mp, sdp = mean_sd(sh_max)
        per_syn = {}
        M = len(alpha); amap = {c: i for i, c in enumerate(alpha)}
        for per in (5, 8, 12, 18):
            accs = []
            for i in range(n_ctrl):
                off = (i * 197) % (len(ho_src) - N)
                pt = ho_src[off:off+N]
                key = [rng.randrange(M) for _ in range(per)]
                syn_ct = "".join(alpha[(amap[pt[j]] + key[j % per]) % M] for j in range(N))
                dec = best_periodic_mod(syn_ct, per, "vig", alpha, freqs)
                accs.append(char_acc(pt, dec))
            per_syn[f"p{per}"] = {"syn_pass80": sum(1 for a in accs if a >= 0.80), "syn_n": n_ctrl, "syn_mean_acc": round(sum(accs)/len(accs), 3)}
        m3_res[tag] = {
            "real_best": round(best_r[0], 2), "best_p": best_r[1], "best_mode": best_r[2],
            "shuf_max_mean": round(mp, 2), "shuf_max_sd": round(sdp, 2),
            "real_z": round((best_r[0] - mp) / (sdp or 1e-6), 2),
            "per_period_syn": per_syn,
        }

    # Model 4: Autokey (L=1..12, EXACT iters=25, FULL n_ctrl shuffled + synthetic) & Progressive
    m4_res = {}
    for tag, alpha, ho_src in (("mod25", ALPHA25, ho25), ("mod26", ALPHA26, ho_raw)):
        ak_r = solve_autokey(ct, alpha, bi, tri, quad, rng, max_len=12, iters=25)
        ak_sh = [solve_autokey("".join(rng.sample(ct, N)), alpha, bi, tri, quad, rng, max_len=12, iters=25)[0] for _ in range(n_ctrl)]
        ma, sda = mean_sd(ak_sh)
        M = len(alpha); amap = {c: i for i, c in enumerate(alpha)}
        ak_syn = []
        for i in range(n_ctrl):
            off = (i * 181) % (len(ho_src) - N)
            pt = ho_src[off:off+N]
            plen = 3 + (i % 6)
            pr = [rng.randrange(M) for _ in range(plen)]
            key = pr + [amap[c] for c in pt]
            syn_ct = "".join(alpha[(amap[pt[j]] + key[j]) % M] for j in range(N))
            _, _, _, dec = solve_autokey(syn_ct, alpha, bi, tri, quad, rng, max_len=12, iters=25)
            ak_syn.append(char_acc(pt, dec))
        pr_r = solve_progressive(ct, alpha, bi, tri, quad)
        pr_sh = [solve_progressive("".join(rng.sample(ct, N)), alpha, bi, tri, quad)[0] for _ in range(n_ctrl)]
        mpr, sdpr = mean_sd(pr_sh)
        pr_syn = []
        for i in range(n_ctrl):
            off = (i * 179) % (len(ho_src) - N)
            pt = ho_src[off:off+N]
            bk = rng.randrange(M); stp = 1 + rng.randrange(M - 1)
            syn_ct = "".join(alpha[(amap[pt[j]] + bk + stp * j) % M] for j in range(N))
            _, _, _, dec = solve_progressive(syn_ct, alpha, bi, tri, quad)
            pr_syn.append(char_acc(pt, dec))
        m4_res[tag] = {
            "autokey_real": round(ak_r[0], 2), "autokey_best_L": ak_r[1], "autokey_mode": ak_r[2],
            "autokey_shuf_mean": round(ma, 2), "autokey_shuf_sd": round(sda, 2),
            "autokey_z": round((ak_r[0] - ma) / (sda or 1e-6), 2),
            "autokey_syn_pass80": sum(1 for a in ak_syn if a >= 0.80), "autokey_syn_n": n_ctrl,
            "autokey_syn_mean_acc": round(sum(ak_syn) / len(ak_syn), 3),
            "prog_real": round(pr_r[0], 2), "prog_shuf_mean": round(mpr, 2), "prog_shuf_sd": round(sdpr, 2),
            "prog_z": round((pr_r[0] - mpr) / (sdpr or 1e-6), 2),
            "prog_syn_pass80": sum(1 for a in pr_syn if a >= 0.80), "prog_syn_n": n_ctrl,
        }

    # Model 5: Straight-Stator Kryha-39 (17 sectors, FULL n_ctrl shuffled & synthetic, IDENTICAL effort)
    m5_res = {}
    for tag, alpha, freqs, ho_src in (("mod25", ALPHA25, f25, ho25), ("mod26", ALPHA26, f26, ho_raw)):
        kr_r, kr_sec, _ = solve_straight_stator_kryha(ct, alpha, freqs, bi, tri, quad, rng, restarts=2, steps=600)
        kr_sh = [solve_straight_stator_kryha("".join(rng.sample(ct, N)), alpha, freqs, bi, tri, quad, rng, restarts=2, steps=600)[0] for _ in range(n_ctrl)]
        mk, sdk = mean_sd(kr_sh)
        M = len(alpha); amap = {c: i for i, c in enumerate(alpha)}
        kr_syn = []
        for i in range(n_ctrl):
            off = (i * 163) % (len(ho_src) - N)
            pt = ho_src[off:off+N]
            perm = list(range(M)); rng.shuffle(perm)
            sec = rng.randrange(17)
            pos = 0; syn_ct = []
            for j, ch in enumerate(pt):
                pos = (pos + KRYHA_WHEEL_39[(sec + j) % 17]) % M
                syn_ct.append(alpha[(perm[amap[ch]] + pos) % M])
            _, _, dec = solve_straight_stator_kryha("".join(syn_ct), alpha, freqs, bi, tri, quad, rng, restarts=2, steps=600)
            kr_syn.append(char_acc(pt, dec))
        m5_res[tag] = {
            "real_score": round(kr_r, 2), "best_sec": kr_sec,
            "shuf_mean": round(mk, 2), "shuf_sd": round(sdk, 2),
            "real_z": round((kr_r - mk) / (sdk or 1e-6), 2),
            "syn_pass80": sum(1 for a in kr_syn if a >= 0.80), "syn_n": n_ctrl,
            "syn_mean_acc": round(sum(kr_syn) / len(kr_syn), 3),
        }

    sib_audit = audit_siblings(HERE / "siblings_system_k.tsv")
    stolba_scr = stolba_wiring_screen(ct, bi, tri, quad, rng, n_ctrl=n_ctrl)

    return {
        "target": "tuka1941",
        "catalogue_id": 5280,
        "full_mode": full_mode,
        "n_ctrl": n_ctrl,
        "length_full": len(full),
        "distinct_full": len(set(full)),
        "diagnostics": diag,
        "pos5_marginals": pos5,
        "sibling_system_k_audit": sib_audit,
        "stolba_wiring_and_stepping": stolba_scr,
        "controls_S182_drop_head6": {
            "model1_mono_cipher_c": m1_res,
            "model2_transposition_xqr": m2_res,
            "model3_periodic_p1_25": m3_res,
            "model4_autokey_progressive": m4_res,
            "model5_straight_stator_kryha39": m5_res,
        },
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true", help="Fast structural parity check (zero writes)")
    ap.add_argument("--full", action="store_true", help="Full n_ctrl=20 equal-effort run (zero writes)")
    ap.add_argument("--out-json", type=str, default="", help="Optional path to write JSON output")
    args = ap.parse_args()

    if args.verify:
        full = load_transcription(HERE / "transcription.txt")
        assert len(full) == 188, f"Expected 188 letters, got {len(full)}"
        assert len(set(full)) == 25 and "W" not in full, "Expected 25 distinct letters with W absent"
        assert len(full[6:]) == 182, "Expected S_182_drop_head6 length 182"
        c25 = round(chi2_unif(full, ALPHA25), 2)
        assert c25 == 21.31, f"chi2_unif_25 mismatch: {c25}"
        assert round(ic1(full), 5) == 0.03942, f"IC1 mismatch: {ic1(full):.5f}"
        sib = audit_siblings(HERE / "siblings_system_k.tsv")
        assert sib["pooled_letters"] == 1264 and sib["pooled_w_count"] == 0, f"Sibling mismatch: {sib}"
        assert all(len(w) == 25 and set(w) == set(ALPHA25) for w in STOLBA_WIRINGS.values())
        print(f"reproduce_controls --verify OK: N={len(full)}, S182={len(full[6:])}, K=25, IC1={ic1(full):.5f}, chi2_25={c25}, sib_N={sib['pooled_letters']}, sib_W=0, stolba_bijections=11")
        return 0

    res = run_suite(full_mode=args.full)
    if args.out_json:
        pathlib.Path(args.out_json).write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(res, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
